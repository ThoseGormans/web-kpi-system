"""Test the private Phase 1 report. Requires ReportLab and pypdf."""

import io
import json
import re
import subprocess
import sys
import tempfile
import unittest
from collections import Counter
from pathlib import Path
from statistics import median

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills" / "web-kpi-system" / "scripts"
INPUT = ROOT / "tests" / "booking.json"
sys.path.insert(0, str(SCRIPTS))
import build_phase_one as builder


def page_text(page):
    return " ".join(page.extract_text().split())


class PhaseOneTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(INPUT.read_text(encoding="utf-8"))

    def test_example_includes_all_findings(self):
        pdf = PdfReader(ROOT / "examples" / "booking-findings.pdf")
        self.assertEqual(len(pdf.pages), 1 + len(self.data["recommendations"]))
        text = page_text(pdf.pages[0])
        generated = PdfReader(io.BytesIO(builder.render(self.data)))
        self.assertEqual([page_text(p) for p in pdf.pages], [page_text(p) for p in generated.pages])
        for field in ("project", "scope", "summary", "coverage"):
            self.assertIn(self.data[field], text)
        self.assertIn("Key performance indicators (KPIs)", text)
        self.assertLess(text.index(self.data["summary"]), text.index(self.data["coverage"]))
        for value in self.data["tasks"][0].values():
            self.assertIn(value, text)
        evidence = json.loads(INPUT.with_name("booking-evidence.json").read_text(encoding="utf-8"))
        bookings = {row["bookingKey"]: row["confirmedAt"] for row in evidence["E2"]}
        self.assertEqual(Counter(when[:10] for when in bookings.values()),
                         {"2026-06-02": 1, "2026-06-05": 2})
        self.assertIn(f"{len(bookings)} confirmed bookings", text)
        for key in bookings:
            self.assertNotIn(key, text)
        self.assertIn("number of attempts is unknown", text)
        self.check_recommendations(pdf, self.data, "booking-register.md")
        self.assertIn("Count each attempt once", self.data["recommendations"][1]["definition"])

    def check_recommendations(self, pdf, data, register_name):
        register = (ROOT / "examples" / register_name).read_text(encoding="utf-8")
        start = len(data["tasks"])
        self.assertEqual(len(pdf.pages), start + len(data["recommendations"]))
        for priority, kpi in enumerate(data["recommendations"], 1):
            text = page_text(pdf.pages[start + priority - 1])
            for field in ("title", "definition", "category", "page", "status", "source",
                          "implementation", "test", "action"):
                self.assertIn(kpi[field], text)
                self.assertIn(kpi[field], register)
            self.assertIn(f"Priority {priority}", text)
            self.assertIn("Rule version " + kpi["version"], text)
            self.assertIn("Pending review", text)
            self.assertLess(text.index(kpi["definition"]), text.index(kpi["action"]))
            self.assertLess(text.index(kpi["action"]), text.index(kpi["source"]))
            self.assertIn(data["appType"], text)
            self.assertIn(data["scope"], text)
            self.assertIn(f"Implement {kpi['id']} version {kpi['version']}", register)

    def test_legacy_audit_sheets_keep_scope_and_version(self):
        self.data.pop("recommendations")
        self.data.pop("appType")
        self.data["version"] = "1"
        second = dict(self.data["tasks"][0], title="T2 · Check a different rule")
        self.data["tasks"].append(second)
        pdf = PdfReader(io.BytesIO(builder.render(self.data)))
        self.assertEqual(len(pdf.pages), 2)
        for n, page in enumerate(pdf.pages):
            content = page_text(page)
            self.assertIn("Fictional example", content)
            self.assertIn(self.data["scope"], content)
            self.assertIn("Version 1", content)
            self.assertIn(self.data["tasks"][n]["title"], content)
            self.assertNotIn(self.data["tasks"][1 - n]["title"], content)

    def test_inventory_example_matches_its_findings(self):
        packet = INPUT.parent / "inventory"
        data = json.loads((packet / "findings.json").read_text(encoding="utf-8"))
        report = json.loads((packet / "snapshot.json").read_text(encoding="utf-8"))["report"]
        pdf = PdfReader(ROOT / "examples" / "inventory-findings.pdf")
        pages = [page_text(page) for page in pdf.pages]
        generated = PdfReader(io.BytesIO(builder.render(data)))
        self.assertEqual(pages, [page_text(page) for page in generated.pages])
        self.assertIn(report["photoCoverage"], " ".join(pages))
        for text, task in zip(pages, data["tasks"]):
            self.assertIn("Fictional example", text)
            for value in task.values():
                self.assertIn(value, text)
        self.check_recommendations(pdf, data, "inventory-register.md")
        dashboard = (ROOT / "examples" / "inventory.html").read_text(encoding="utf-8")
        payload = re.search(r'<script id="dashboard-data" type="application/json">(.*?)</script>',
                            dashboard, re.DOTALL)
        self.assertIsNotNone(payload)
        dashboard_rules = {(item["id"], item["version"]): item["rule"]
                           for item in json.loads(payload.group(1))["items"]}
        self.assertEqual(dashboard_rules, {(kpi["id"], kpi["version"]): kpi["definition"]
                                         for kpi in data["recommendations"]})

    def test_markup_is_plain_text(self):
        hostile = '<img src="private.png"> (test) /OpenAction'
        self.data["fictional"] = False
        self.data["tasks"][0]["action"] = hostile
        self.data["recommendations"][0]["implementation"] = hostile
        pdf = PdfReader(io.BytesIO(builder.render(self.data)))
        self.assertIn(hostile, page_text(pdf.pages[0]))
        self.assertNotIn("Fictional example", page_text(pdf.pages[0]))
        self.assertNotIn("/Annots", pdf.pages[0])
        self.assertNotIn("/OpenAction", pdf.trailer["/Root"])
        self.assertNotIn(hostile, str(pdf.metadata))
        recommendation = pdf.pages[len(self.data["tasks"])]
        self.assertIn(hostile, page_text(recommendation))
        self.assertNotIn("/Annots", recommendation)

    def test_store_report_matches_walkthrough_rules_and_checks(self):
        data = json.loads((ROOT / "tests/store-findings.json").read_text(encoding="utf-8"))
        guide = (ROOT / "docs/STORE-WALKTHROUGH.md").read_text(encoding="utf-8").replace("**", "")
        pdf = PdfReader(ROOT / "examples/store-findings.pdf")
        pages = [page_text(page) for page in pdf.pages]
        rebuilt = PdfReader(io.BytesIO(builder.render(data)))
        self.assertEqual(pages, [page_text(page) for page in rebuilt.pages])
        cart_ages = [48, 72]
        shopper_idle_hours = [5, 30]
        paid_orders = ["order-a", "order-a", "order-b"]
        eligible_customers = set("abcde")
        active_customers = {"a", "b"}
        expected = {
            "C1": f"{len(cart_ages)} carts",
            "C2": f"{sum(hours >= 24 for hours in shopper_idle_hours)} idle cart",
            "C3": f"{median(cart_ages):g} hours",
            "O1": f"{len(set(paid_orders))} orders",
            "U1": f"{len(active_customers)} active customers",
            "U2": f"{len(eligible_customers - active_customers)} inactive customers",
        }
        self.assertEqual([kpi["id"] for kpi in data["recommendations"]], list(expected))
        self.assertEqual(len(pages), 1 + len(expected))
        for index, kpi in enumerate(data["recommendations"], 1):
            with self.subTest(kpi=kpi["id"]):
                self.assertIn(kpi["definition"], pages[index])
                self.assertIn(kpi["implementation"], pages[index])
                self.assertIn(f'| {kpi["id"]} · {kpi["category"]} | {kpi["title"]}. {kpi["definition"]} |', guide)
                matching_rows = [line for line in guide.splitlines()
                                 if line.startswith(f'| {kpi["id"]} |')]
                self.assertTrue(any(kpi["source"] in line and kpi["implementation"] in line
                                    for line in matching_rows))
                self.assertIn(expected[kpi["id"]], pages[index])
                self.assertIn(f'| {kpi["id"]} | {expected[kpi["id"]]} |', guide)
        self.assertIn("If a missing time could change the count, show Unknown", pages[2])
        self.assertIn("If C1 has no carts, show No eligible records", pages[3])

    def test_example_sentences_use_at_most_twenty_words(self):
        # The project limit applies to our sample prose. Customer inputs can contain exact source text.
        for path in (INPUT, INPUT.parent / "store-findings.json", INPUT.parent / "inventory/findings.json"):
            data = json.loads(path.read_text(encoding="utf-8"))
            for row in (data, *data["tasks"], *data["recommendations"]):
                for field in ("summary", "coverage", "action", "saved", "reported", "rule", "check", "gap",
                              "next", "status", "definition", "page", "source", "implementation", "test"):
                    for sentence in re.split(r"(?<=[.!?])\s+", row.get(field, "")):
                        with self.subTest(sample=path.name, field=field, sentence=sentence):
                            self.assertLessEqual(len(sentence.split()), 20)

    def test_incomplete_or_duplicate_proposals_raise(self):
        kpi = self.data["recommendations"][0]
        incomplete = dict(kpi)
        del incomplete["page"]
        for changes in (dict(recommendations={}), dict(recommendations=[incomplete]),
                        dict(recommendations=[kpi, dict(kpi)])):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                builder.render(dict(self.data, **changes))
        for key in ("appType", "recommendations"):
            incomplete = dict(self.data)
            del incomplete[key]
            with self.subTest(key=key), self.assertRaises(ValueError):
                builder.render(incomplete)

    def test_invalid_or_clipped_content_is_rejected(self):
        for change in (dict(tasks=[]), dict(coverage=""), dict(project="水"),
                       dict(fictional=1), dict(internal="private"), dict(tasks=[{}]),
                       dict(tasks=[dict(self.data["tasks"][0], action="W" * 90)])):
            with self.subTest(change=change), self.assertRaises(ValueError):
                builder.render(dict(self.data, **change))
        task = self.data["tasks"][0]
        for key in task:
            if key != "title":
                task[key] = "Wide words. " * 25
        with self.assertRaises(ValueError):
            builder.render(self.data)

    def test_cli_preserves_files_and_rejects_incomplete_reports(self):
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "input.json"
            out = Path(folder) / "report.pdf"
            cmd = [sys.executable, "-B", str(SCRIPTS / "build_phase_one.py"), str(source), str(out)]
            for bad in ('{"project":"private","project":"X"}',
                        json.dumps(dict(self.data, tasks=[*self.data["tasks"], {}]))):
                source.write_text(bad, encoding="utf-8")
                result = subprocess.run(cmd, capture_output=True)
                self.assertNotEqual(result.returncode, 0)
                self.assertNotIn(b"private", result.stderr)
                self.assertFalse(out.exists())
            source.write_bytes(INPUT.read_bytes())
            subprocess.run(cmd, check=True)
            first = out.read_bytes()
            source.write_text(json.dumps(dict(self.data, version="2")), encoding="utf-8")
            self.assertNotEqual(subprocess.run(cmd, capture_output=True).returncode, 0)
            self.assertEqual(first, out.read_bytes())


if __name__ == "__main__":
    unittest.main()
