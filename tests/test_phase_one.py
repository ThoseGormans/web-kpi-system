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
INPUT = ROOT / "tests" / "booking-v3.json"
sys.path.insert(0, str(SCRIPTS))
import build_phase_one as builder


def page_text(page):
    return " ".join(page.extract_text().split())


class PhaseOneTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(INPUT.read_text(encoding="utf-8"))

    def test_saved_booking_report_reproduces_the_supplied_evidence(self):
        pdf = PdfReader(io.BytesIO(builder.render(self.data)))
        text = page_text(pdf.pages[0])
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
        for page, definition in zip(list(pdf.pages)[1:], self.data["recommendations"]):
            self.assertIn(definition["definition"], page_text(page))
        self.assertIn("Count each attempt once", self.data["recommendations"][1]["definition"])

    def check_recommendations(self, pdf, data, register_name):
        register = (ROOT / "examples" / register_name).read_text(encoding="utf-8")
        start = len(data["tasks"])
        end = start + len(data["recommendations"])
        self.assertRegex(register, rf"(?i)report version {re.escape(data['version'])}\b")
        self.assertIn(f"Selected for definition: {len(data['recommendations'])}", page_text(pdf.pages[0]))
        self.assertIn(f"Excluded: {len(data['excluded'])}", page_text(pdf.pages[0]))
        for index, kpi in enumerate(data["recommendations"], start):
            text = page_text(pdf.pages[index])
            for field in ("title", "definition", "category", "page", "status", "source",
                          "implementation", "test", "action", "example", "gap",
                          "population", "period", "audience", "exclusions"):
                self.assertIn(kpi[field], text)
                self.assertIn(kpi[field], register)
            self.assertIn("Selected for definition", text)
            self.assertIn("Rule version " + kpi["version"], text)
            self.assertIn(data["appType"], text)
            self.assertIn("Version " + data["version"], text)
            self.assertIn(f"Implement {kpi['id']} version {kpi['version']}", register)

        excluded_register = register.partition("## Excluded recommendations")[2].split("\n## ", 1)[0]
        self.assertTrue(excluded_register.strip())
        exclusion_text = " ".join(page_text(page) for page in list(pdf.pages)[end:])
        self.assertEqual(bool(exclusion_text), bool(data["excluded"]))
        for item in data["excluded"]:
            self.assertIn("Excluded recommendations", exclusion_text)
            self.assertIn("Owner chose No", exclusion_text)
            for value in item.values():
                self.assertIn(value, exclusion_text)
                self.assertIn(value, excluded_register)
            self.assertNotIn(f"Implement {item['id']} version", register)

    def test_legacy_audit_sheets_keep_scope_and_version(self):
        self.data.pop("excluded")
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

    def test_saved_legacy_proposal_is_not_counted_as_a_selection(self):
        self.data.pop("excluded")
        for kpi in self.data["recommendations"]:
            for field in ("example", "gap", "population", "period", "audience", "exclusions"):
                kpi.pop(field)
        pdf = PdfReader(io.BytesIO(builder.render(self.data)))
        self.assertEqual(len(pdf.pages), len(self.data["tasks"]) + len(self.data["recommendations"]))
        for index, kpi in enumerate(self.data["recommendations"], len(self.data["tasks"])):
            text = page_text(pdf.pages[index])
            self.assertIn(kpi["definition"], text)
            self.assertNotIn("Selected for definition", text)

    def test_all_declined_recommendations_stay_separate(self):
        self.data["recommendations"] = []
        self.data["excluded"] = [{"id": f"E{n}", "title": f"Declined measure {n:02}"} for n in range(12)]
        pdf = PdfReader(io.BytesIO(builder.render(self.data)))
        pages = [page_text(page) for page in pdf.pages]
        self.assertIn("Selected for definition: 0", pages[0])
        self.assertIn("Excluded: 12", pages[0])
        self.assertGreater(len(pages), len(self.data["tasks"]))
        for index, text in enumerate(pages, 1):
            self.assertIn(f"Page {index} of {len(pages)}", text)
            self.assertIn("Version " + self.data["version"], text)
        for item in self.data["excluded"]:
            matching = [text for text in pages if item["title"] in text]
            self.assertEqual(len(matching), 1)
            self.assertIn("Excluded recommendations", matching[0])
            self.assertNotIn("What to change", matching[0])
        self.assertNotIn("Declined measure", pages[0])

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
        self.assertIn("Excluded: 0", pages[0])
        for index, kpi in enumerate(data["recommendations"], 1):
            with self.subTest(kpi=kpi["id"]):
                self.assertIn(kpi["definition"], pages[index])
                self.assertIn(kpi["implementation"], pages[index])
                for field in ("action", "population", "period", "exclusions", "audience", "gap", "example"):
                    self.assertIn(kpi[field], pages[index])
                    self.assertIn(kpi[field], guide)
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
        for path in (INPUT, INPUT.with_name("booking.json"), INPUT.parent / "store-findings.json",
                     INPUT.parent / "inventory/findings.json"):
            data = json.loads(path.read_text(encoding="utf-8"))
            discovery = data.get("discovery", {})
            rows = (data, *data["tasks"], *data["recommendations"], *data["excluded"],
                    *data.get("decisionCards", ()),
                    *(row for group in discovery.values() if isinstance(group, list) for row in group))
            for row in rows:
                for field in ("summary", "coverage", "action", "saved", "reported", "rule", "check", "gap",
                              "next", "status", "definition", "page", "source", "implementation", "test",
                              "population", "period", "audience", "exclusions", "example", "reason", "meaning",
                              "track", "filters", "expansions", "timezone", "sourceSummary", "calculation",
                              "notes", "fit", "question", "outcome", "risk", "comparison", "observation",
                              "interpretation", "breakdown", "decision", "limits"):
                    for sentence in re.split(r"(?<=[.!?])\s+", row.get(field, "")):
                        with self.subTest(sample=path.name, field=field, sentence=sentence):
                            self.assertLessEqual(len(sentence.split()), 20)

    def test_incomplete_or_duplicate_proposals_raise(self):
        kpi = self.data["recommendations"][0]
        for field in ("page", "source", "action", "gap", "example", "population", "period", "audience", "exclusions"):
            incomplete = dict(kpi)
            del incomplete[field]
            with self.subTest(field=field), self.assertRaises(ValueError):
                builder.render(dict(self.data, recommendations=[incomplete]))
        for changes in (dict(recommendations={}), dict(recommendations=[kpi, dict(kpi)]),
                        dict(recommendations=[kpi, dict(kpi, version="2")]),
                        dict(excluded=[{"id": kpi["id"], "title": kpi["title"]}]),
                        dict(excluded=self.data["excluded"] * 2), dict(excluded=[{"id": "N1"}])):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                builder.render(dict(self.data, **changes))
        for key in ("appType", "recommendations", "excluded"):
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

    def test_final_ids_reject_extra_spaces_in_both_lists(self):
        selected = self.data["recommendations"][0]
        excluded = {"id": "B3", "title": "Another recommendation"}
        for padded in ("  B1", "B1 ", "B  1"):
            for choices in (dict(recommendations=[dict(selected, id=padded)], excluded=[]),
                            dict(recommendations=[selected], excluded=[dict(excluded, id=padded)])):
                with self.subTest(padded=padded, choices=choices), self.assertRaisesRegex(ValueError, "spaces"):
                    builder.render(dict(self.data, **choices))
        report = builder.render(dict(self.data, recommendations=[dict(selected, id="B 1")], excluded=[]))
        self.assertIn("B 1", page_text(PdfReader(io.BytesIO(report)).pages[-1]))

    def test_final_report_and_rule_versions_have_visible_distinct_labels(self):
        kpi = self.data["recommendations"][0]
        for version in (" 3", "3 ", "Review  3"):
            for changes in (dict(version=version), dict(recommendations=[dict(kpi, version=version)])):
                with self.subTest(version=version, fields=list(changes)), self.assertRaisesRegex(ValueError, "spaces"):
                    builder.render(dict(self.data, **changes))

    def test_cli_layout_failure_keeps_excluded_content_private(self):
        item = {"id": "PRIVATE-KPI", "title": "W" * 90}
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "input.json"
            target = Path(folder) / "findings.pdf"
            source.write_text(json.dumps(dict(self.data, excluded=[item])), encoding="utf-8")
            result = subprocess.run([sys.executable, "-B", str(SCRIPTS / "build_phase_one.py"), str(source),
                                     str(target)], capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("too wide", result.stderr)
            for value in item.values():
                self.assertNotIn(value, result.stdout + result.stderr)
            self.assertFalse(target.exists())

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
            source.write_text(json.dumps(dict(self.data, version="4")), encoding="utf-8")
            self.assertNotEqual(subprocess.run(cmd, capture_output=True).returncode, 0)
            self.assertEqual(first, out.read_bytes())


if __name__ == "__main__":
    unittest.main()
