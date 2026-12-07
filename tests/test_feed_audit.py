"""Exercise feed-aware Phase 1 reports and their published, fictional HTTP 503 case."""

import copy
import io
import json
import re
import sys
import unittest
from pathlib import Path

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples"
sys.path.insert(0, str(ROOT / "skills/web-kpi-system/scripts"))
import build_phase_one as builder


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def pdf_pages(source):
    return [" ".join(page.extract_text().split()) for page in PdfReader(source).pages]


class FeedAuditTests(unittest.TestCase):
    def setUp(self):
        self.data = read_json(EXAMPLES / "http-503-input.json")

    def check_selected_kpi_pages(self, pages, kpi, decision_id):
        title = f"{kpi['id']} · {kpi['title']}"
        version = f"{decision_id} / Rule version {kpi['version']}"
        selected = [page for page in pages if title in page and version in page]
        self.assertTrue(selected, f"No definition pages for {title}")

        # Both sections must appear on the first definition page for this exact KPI and rule.
        first_page = selected[0]
        self.assertIn("How to implement this KPI", first_page)
        details, implementation = first_page.split("How to implement this KPI", 1)
        self.assertIn("KPI details", details)
        self.assertIn(kpi["definition"], details.split("KPI details", 1)[1])
        self.assertIn(kpi["implementation"], implementation)
        self.assertIn(kpi["dashboardFeed"]["current"], implementation)
        return selected

    def test_published_pair_reproduces_the_evidence_and_feed_plan(self):
        pages = pdf_pages(EXAMPLES / "http-503-findings.pdf")
        self.assertEqual(pages, pdf_pages(io.BytesIO(builder.render(self.data))))
        path = EXAMPLES / "http-503-register.md"
        register = path.read_text(encoding="utf-8")
        self.assertEqual(register, builder.render_register(self.data, path.name).decode("utf-8"))
        [kpi] = self.data["recommendations"]
        feed_pages = self.check_selected_kpi_pages(pages, kpi, "dc01")
        for field, value in kpi["dashboardFeed"].items():
            with self.subTest(field=field):
                self.assertTrue(any(value in page for page in feed_pages))
                self.assertIn(builder.markdown_text(value), register)

        # Recount E1's final statuses, independently of the controlled diagnostic traces in E2.
        statuses = re.findall(r"\b[1-5]\d\d\b", self.data["tasks"][0]["saved"])
        self.assertEqual(len(statuses), 4)
        failures = statuses.count("503")
        proportion = failures * 100 / len(statuses)
        self.assertEqual(failures, 2)
        for output in (" ".join(pages), register):
            self.assertIn(f"{proportion:g}%", output)
            self.assertIn("a handled exception and ended in 200", output)
            self.assertIn("Only one minute has verified coverage", output)
            self.assertIn("Otherwise show Unknown for the range and identify the missing dates.", output)

    def test_each_selected_kpi_shows_its_own_implementation_below_its_details(self):
        booking = read_json(ROOT / "tests/booking.json")
        booking["reportFormat"] = self.data["reportFormat"]
        first, second = booking["recommendations"]
        first["dashboardFeed"] = copy.deepcopy(self.data["recommendations"][0]["dashboardFeed"])
        with self.assertRaises(builder.Invalid):
            builder.render_register(booking)
        second["dashboardFeed"] = dict(first["dashboardFeed"])
        first["dashboardFeed"]["current"] = "The confirmation list is available."
        second["dashboardFeed"]["current"] = "Linked starts are unavailable."
        booking["recommendations"].reverse()  # Decisions and definitions now have different input orders.
        pages = pdf_pages(io.BytesIO(builder.render(booking)))
        register = builder.render_register(booking).decode("utf-8")
        decisions = {card["id"]: card["decisionId"] for card in booking["decisionCards"]}
        for kpi, other in ((first, second), (second, first)):
            selected = self.check_selected_kpi_pages(pages, kpi, decisions[kpi["id"]])
            self.assertNotIn(other["implementation"], selected[0])
            self.assertNotIn(other["dashboardFeed"]["current"], " ".join(selected))
            heading = f"#### {decisions[kpi['id']]} · {kpi['id']} · {kpi['title']}"
            definition = register.split(heading, 1)[1].split("\n#### ", 1)[0]
            self.assertIn(kpi["dashboardFeed"]["current"], definition)
            self.assertNotIn(other["dashboardFeed"]["current"], definition)
        for kpi in booking["excluded"]:
            title = f"{kpi['id']} · {kpi['title']}"
            self.assertFalse(any(title in page and "How to implement this KPI" in page for page in pages))
            self.assertFalse(any(f"Dashboard feed · {title}" in page for page in pages))

    def test_missing_malformed_and_unknown_feed_fields_cannot_generate_a_register(self):
        rule = self.data["recommendations"][0]
        plan = rule["dashboardFeed"]
        for field in plan:
            rule["dashboardFeed"] = {key: value for key, value in plan.items() if key != field}
            with self.subTest(missing=field), self.assertRaises(builder.Invalid):
                builder.render_register(self.data)
        for invalid in (None, [], dict(plan, current=" "), dict(plan, history=365),
                        dict(plan, source="A" * 301), dict(plan, extra="unrecognized")):
            rule["dashboardFeed"] = invalid
            with self.subTest(invalid=invalid), self.assertRaises(builder.Invalid):
                builder.render_register(self.data)

    def test_long_plans_repeat_the_kpi_and_rule_on_continuation_pages(self):
        [rule] = self.data["recommendations"]
        plan = rule["dashboardFeed"]
        for field in plan:
            plan[field] = f"Evidence for {field}. " + "Check each reporting day. " * 10
            plan[field] = plan[field].strip()
        pages = pdf_pages(io.BytesIO(builder.render(self.data)))
        feed_pages = self.check_selected_kpi_pages(pages, rule, "dc01")
        self.assertGreater(len(feed_pages), 1)
        for value in plan.values():
            self.assertTrue(any(value in page for page in feed_pages))

    def test_oversized_details_group_splits_without_losing_rows_or_kpi_identity(self):
        [rule] = self.data["recommendations"]
        # Each paragraph fits on its own. Together the display rows exceed one continuation page.
        long_fields = (
            (rule, ("audience", "page", "sourceSummary", "example", "gap", "action",
                    "definition", "implementation", "test", "period")),
            (rule["dashboardFeed"], ("current", "history")),
        )
        expected = {}
        for entry, fields in long_fields:
            for field in fields:
                value = (field + " " + "WWWWW " * 50)[:300].rstrip()
                entry[field] = value
                expected[field] = value

        pages = pdf_pages(io.BytesIO(builder.render(self.data)))
        selected = self.check_selected_kpi_pages(pages, rule, "dc01")
        self.assertGreater(len(selected), 2)
        for field, value in expected.items():
            with self.subTest(field=field):
                self.assertTrue(any(value in page for page in selected))

    def test_the_format_marker_is_required_and_cannot_upgrade_an_archived_pdf_only_input(self):
        for marker in (None, "dashboard-feed-v2"):
            data = dict(self.data)
            if marker is None:
                del data["reportFormat"]
            else:
                data["reportFormat"] = marker
            with self.subTest(marker=marker), self.assertRaises(builder.Invalid):
                builder.report_sheets(data)
        legacy = read_json(ROOT / "tests/booking-v3.json")
        builder.report_sheets(legacy)
        legacy["reportFormat"] = self.data["reportFormat"]
        with self.assertRaises(builder.Invalid):
            builder.report_sheets(legacy)


if __name__ == "__main__":
    unittest.main()
