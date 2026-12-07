"""Test the private Phase 1 report. Requires ReportLab and pypdf."""

import io
import json
import subprocess
import sys
import tempfile
import unittest
from collections import Counter
from pathlib import Path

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
        self.assertEqual(len(pdf.pages), 1)
        text = page_text(pdf.pages[0])
        generated = PdfReader(io.BytesIO(builder.render(self.data)))
        self.assertEqual(text, page_text(generated.pages[0]))
        for field in ("project", "scope", "summary", "coverage"):
            self.assertIn(self.data[field], text)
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

    def test_separate_sheets_keep_scope_and_version(self):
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

    def test_markup_is_plain_text(self):
        hostile = '<img src="private.png"> (test) /OpenAction'
        self.data["fictional"] = False
        self.data["tasks"][0]["action"] = hostile
        pdf = PdfReader(io.BytesIO(builder.render(self.data)))
        self.assertIn(hostile, page_text(pdf.pages[0]))
        self.assertNotIn("Fictional example", page_text(pdf.pages[0]))
        self.assertNotIn("/Annots", pdf.pages[0])
        self.assertNotIn("/OpenAction", pdf.trailer["/Root"])
        self.assertNotIn(hostile, str(pdf.metadata))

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
