"""Follow the four fictional shop measures through the report and dashboard delivery."""

import copy
import io
import json
import sys
import unittest
from pathlib import Path

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples"
SAMPLES = ROOT / "tests/multi-source"
sys.path.insert(0, str(ROOT / "skills/web-kpi-system/scripts"))
import build_dashboard as dashboard
import build_phase_one as phase_one


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def pdf_pages(source):
    return [" ".join(p.extract_text().split()) for p in PdfReader(source).pages]


class MultiSourceTests(unittest.TestCase):
    def setUp(self):
        self.packet = read_json(EXAMPLES / "multi-source-input.json")
        self.rules = {entry["id"]: entry for entry in self.packet["recommendations"]}

    def test_published_pair_retains_each_selected_assessment(self):
        pages = pdf_pages(EXAMPLES / "multi-source-findings.pdf")
        self.assertEqual(pages, pdf_pages(io.BytesIO(phase_one.render(self.packet))))
        path = EXAMPLES / "multi-source-register.md"
        register = path.read_text(encoding="utf-8")
        self.assertEqual(register, phase_one.render_register(self.packet, path.name).decode("utf-8"))
        cards = {item["id"]: item["decisionId"] for item in self.packet["decisionCards"]}
        self.assertEqual(set(self.rules), {"H1", "O1", "A1", "F1"})
        self.assertEqual(set(self.rules), set(cards))
        self.assertEqual(set(self.rules), {row["id"] for row in self.packet["discovery"]["candidates"]})
        self.assertEqual(set(self.rules), {key for row in self.packet["discovery"]["pageMap"] for key in row["kpis"]})
        self.assertIn("Dashboard data sources", pages[0])

        for key, rule in self.rules.items():
            with self.subTest(key=key):
                title = f"{key} · {rule['title']}"
                self.assertIn(title, pages[0])
                self.assertIn(rule["dashboardFeed"]["collection"], pages[0])
                version = f"{cards[key]} / Rule version {rule['version']}"
                sheets = [page for page in pages if title in page and version in page]
                self.assertTrue(sheets)
                details, assessment = sheets[0].split("Data Source & Implementation Assessment", 1)
                self.assertIn(rule["definition"], details)
                self.assertIn(rule["implementation"], assessment)
                section = register.split(f"#### {cards[key]} · {title}", 1)[1].split("\n#### ", 1)[0]
                assessment_text = section.split("##### Data Source & Implementation Assessment", 1)[1].split("**Draft implementation prompt**", 1)[0]
                for field in ("status", "calculation"):
                    self.assertTrue(any(rule[field] in page for page in sheets))
                    self.assertIn(phase_one.markdown_text(rule[field]), assessment_text)
                for field, value in rule["dashboardFeed"].items():
                    with self.subTest(field=field):
                        self.assertTrue(any(value in page for page in sheets))
                        self.assertIn(phase_one.markdown_text(value), section)

    def test_collection_matches_the_business_event_and_reuses_one_store(self):
        plans = {key: rule["dashboardFeed"] for key, rule in self.rules.items()}
        self.assertEqual(len({plan["resultStore"] for plan in plans.values()}), 1)
        self.assertEqual(len({plan["refresh"] for plan in plans.values()}), 4)
        expected = {
            "H1": ("export files", "500 through 599", "503"),
            "O1": ("SQL Server reporting view", "first created", "payment time"),
            "A1": ("Cosmos DB change feed", "saved an item", "placed an order"),
            "F1": ("completion prefix", "file version", "first successful import"),
        }
        for key, (collection, event, boundary) in expected.items():
            with self.subTest(key=key):
                self.assertIn(collection, plans[key]["collection"])
                self.assertIn(event, self.rules[key]["definition"])
                self.assertIn(boundary, self.rules[key]["definition"])
                self.assertIn("ShopKpiDaily", plans[key]["resultStore"])
                self.assertIn("signed-in operator's shop access", plans[key]["retrieval"])

    def test_v2_rejects_missing_assessment_fields_for_any_selected_kpi(self):
        for field in ("collection", "resultStore", "retrieval"):
            incomplete = copy.deepcopy(self.packet)
            del incomplete["recommendations"][-1]["dashboardFeed"][field]
            with self.subTest(field=field), self.assertRaises(phase_one.Invalid):
                phase_one.render_register(incomplete)

    def test_application_inventory_survives_declining_all_recommendations(self):
        packet = read_json(ROOT / "tests/app-monitoring.json")
        entries = packet["discovery"]["appMonitoring"]
        pages = pdf_pages(io.BytesIO(phase_one.render(packet)))
        report_section = " ".join(page for page in pages if "Application alerts and dashboards" in page)
        register = phase_one.render_register(packet).decode("utf-8")
        register_section = register.split("## Application alerts and dashboards (3)", 1)[1].split("\n## ", 1)[0]
        for entry in entries:
            for field, value in entry.items():
                with self.subTest(title=entry["title"], field=field):
                    self.assertIn(value, report_section)
                    self.assertIn(phase_one.markdown_text(value), register_section)
        self.assertIn("Selected definitions (0)", register)
        self.assertIn("Excluded recommendations (2)", register)
        self.assertNotIn("Draft implementation prompt", register)

    def test_current_report_requires_a_monitoring_inventory_even_when_access_is_unknown(self):
        self.packet["reportFormat"] = "dashboard-feed-v3"
        discovery = self.packet["discovery"]
        with self.assertRaises(phase_one.Invalid):
            phase_one.report_sheets(self.packet)
        check = dict(title="iOS dashboard list", kind="Source check", scope="iOS app", rule="Unknown",
                     source="Owner confirmed the list was restricted.", audience="Unknown", response="Ask the mobile lead.",
                     coverage="Contents unverified.")
        for value in ([], "Unknown", [None], [dict(check, kind="Server hardware")], [dict(check, coverage="")]):
            discovery["appMonitoring"] = value
            with self.subTest(value=value), self.assertRaises(phase_one.Invalid):
                phase_one.report_sheets(self.packet)
        discovery["appMonitoring"] = [check]
        report = " ".join(pdf_pages(io.BytesIO(phase_one.render(self.packet))))
        self.assertIn("iOS dashboard list", report)
        self.assertIn("Contents unverified.", report)
        self.assertIn("Dashboard data sources", report)
        self.assertIn(self.rules["O1"]["dashboardFeed"]["resultStore"], report)

    def test_dashboard_and_private_guide_reproduce_the_source_handoff(self):
        data = read_json(SAMPLES / "dashboard.json")
        sources = read_json(SAMPLES / "sources.json")
        public_html = (EXAMPLES / "multi-source.html").read_bytes().replace(b"\r\n", b"\n")
        generated = dashboard.render(data, dashboard.TEMPLATE.read_bytes()).replace(b"\r\n", b"\n")
        self.assertEqual(public_html, generated)
        guide = (EXAMPLES / "multi-source-guide.md").read_text(encoding="utf-8")
        self.assertEqual(guide, dashboard.guide_text(data, sources))
        blocks = [part.split("\n~~~", 1)[0].replace("\n    | ", " ")
                  for part in guide.split("~~~text\n")[1:]]

        public = {item["id"]: item for item in data["items"]}
        private = {(item["id"], item["version"]): item for item in sources["items"]}
        self.assertEqual({key: item["value"] for key, item in public.items()},
                         {"H1": "Unknown", "O1": "3", "A1": "2", "F1": "1"})
        cutoffs = {"H1": "12:00 to 12:01 UTC", "O1": "00:10 UTC", "A1": "01:00 UTC", "F1": "00:30 UTC"}
        for key, rule in self.rules.items():
            with self.subTest(key=key):
                self.assertEqual(public[key]["version"], rule["version"])
                self.assertEqual(public[key]["rule"], rule["definition"])
                self.assertIn(cutoffs[key], public[key]["source"])
                plan = rule["dashboardFeed"]
                self.assertEqual(private[key, rule["version"]]["dashboardFeed"], plan)
                [block] = [part for part in blocks if f"Identifier  {key}\n" in part]
                for field in ("collection", "resultStore", "retrieval"):
                    self.assertIn(plan[field], block)
                    self.assertNotIn(plan[field].encode("utf-8"), public_html)
                self.assertNotIn("dashboardFeed", public[key])
        self.assertNotIn(b"ShopKpiDaily", public_html)


if __name__ == "__main__":
    unittest.main()
