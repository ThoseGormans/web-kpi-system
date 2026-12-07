"""Check Phase 1 discovery content and decisions without creating a PDF."""

import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills/web-kpi-system/scripts"))
import build_phase_one as builder


def packet():
    data = json.loads((ROOT / "tests/booking-v3.json").read_text(encoding="utf-8"))
    booking = data["recommendations"][0]
    data["recommendations"] = [booking]
    data["excluded"] = [{"id": "A1", "title": "Returning accounts"}]
    audit = dict(id=booking["id"], title=booking["title"], status="Can calculate", priority="Core",
                 rule="The owner has no booking report.", source="Private confirmation list E2.",
                 coverage="All confirmations in the supplied week.", gap="Verify first confirmation in the service.",
                 decision="Use the count to decide whether to add a class.")
    data["discovery"] = {
        "journeys": [dict(title="Book a class", actors="Visitor and class owner.",
                          goal="Reserve one place.", start="Visitor submits the request.",
                          ready="The service saves the booking and shows confirmation.", evidence="Owner notes and E2.")],
        "research": [dict(title="Timing a named task", url="https://www.w3.org/TR/user-timing-3/",
                          checked="2026-12-06", fit="Marks could distinguish form submission from visible confirmation.")],
        "candidates": [
            audit,
            dict(audit, id="A1", title="Returning accounts", status="Data missing", priority="Supporting",
                 decision="Compare repeat use if an account history exists."),
            dict(audit, id="D1", title="Confirmation paint time", status="Data missing", priority="Supporting",
                 offered=False, decision="Keep this diagnostic for investigating slow confirmations."),
        ],
        "story": [dict(title="Class demand", comparison="3 bookings in one complete week. No prior week.",
                       observation="Three distinct bookings reached confirmation.", interpretation="Trend unknown.",
                       breakdown="Compare classes only with complete records.", decision="Review session capacity.",
                       limits="No record of abandoned attempts.")],
        "pageMap": [dict(title="Class owner summary", sourcePage="Booking form", displayPage="Private owner summary",
                         audience="Class owner", kpis=[booking["id"]], prompt="Draft only. Count saved bookings on the server.")],
        "performance": [],
    }
    return data


class DiscoveryTests(unittest.TestCase):
    def test_report_content_keeps_different_dispositions_and_their_evidence(self):
        data = packet()
        original = copy.deepcopy(data)
        sheets = builder.report_sheets(data)
        sections = {title: groups for title, groups, _ in sheets}
        rows = {entry["id"]: entry for _, entry, _ in sections["Coverage audit"]}
        self.assertEqual({key: row["review"] for key, row in rows.items()},
                         {"B1": "Selected", "A1": "Owner declined", "D1": "Not offered"})
        self.assertEqual(rows["D1"]["priority"], "Supporting")
        self.assertIn("diagnostic", rows["D1"]["decision"])
        self.assertEqual(sections["Page map"][0][1]["kpis"], "B1")
        for field in ("comparison", "observation", "interpretation", "breakdown", "decision", "limits"):
            self.assertEqual(sections["What the evidence shows"][0][1][field],
                             data["discovery"]["story"][0][field])
        self.assertEqual(data, original)

    def test_unanswered_offers_and_conflicting_audits_cannot_finish(self):
        for changes in ({"offered": True}, {"id": "A1"}, {"priority": "Maybe"}, {"offered": "false"},
                        {"status": "Good"}, {"decision": ""}, {"status": "Does not apply", "offered": True}):
            data = packet()
            data["discovery"]["candidates"][2].update(changes)
            with self.subTest(changes=changes), self.assertRaises(builder.Invalid):
                builder.report_sheets(data)
        data = packet()
        data["discovery"]["candidates"][0]["title"] = "A different KPI"
        with self.assertRaises(builder.Invalid):
            builder.report_sheets(data)

    def test_page_map_can_describe_audited_pages_and_only_draft_selected_changes(self):
        data = packet()
        row = data["discovery"]["pageMap"][0]
        row["kpis"] = ["A1", "D1"]
        with self.assertRaises(builder.Invalid):
            builder.report_sheets(data)
        del row["prompt"]
        with self.assertRaisesRegex(builder.Invalid, "every selected KPI"):
            builder.report_sheets(data)
        data["discovery"]["pageMap"].append(dict(row, kpis=["B1"]))
        mapped = next(groups for title, groups, _ in builder.report_sheets(data) if title == "Page map")
        self.assertEqual(mapped[0][1]["kpis"], "A1, D1")
        for ids in (["missing"], ["A1", "A1"], [], "A1", [{}]):
            row["kpis"] = ids
            with self.subTest(ids=ids), self.assertRaises(builder.Invalid):
                builder.report_sheets(data)

    def test_measurement_preserves_attempt_boundaries_outcomes_and_conditions(self):
        data = packet()
        name = "Booking confirmation ready time"
        data["recommendations"][0]["title"] = data["discovery"]["candidates"][0]["title"] = name
        timing = dict(id="B1", title=name, boundaries="Submit to the first usable confirmation for that request.",
                      eligibility="One authorized booking attempt. Keep repeated notifications under its ID.",
                      calculation="Milliseconds on the same client clock. Monthly median, p95, and sample count.",
                      coverage="Only foreground browser sessions with both marks.", outcomes="Show errors, timeouts and incomplete attempts.",
                      conditions="Separate cached and newly fetched results.", response="Investigate slow confirmations.")
        data["discovery"]["performance"] = [timing]
        group = next(groups for title, groups, _ in builder.report_sheets(data) if title == "Journey measurement")
        self.assertEqual(group[0][1], timing)
        for change in (dict(id="D1", title="Confirmation paint time"), dict(id="A1", title="Returning accounts"),
                       dict(coverage=""), dict(boundaries=""), dict(conditions="")):
            data["discovery"]["performance"] = [dict(timing, **change)]
            with self.subTest(change=change), self.assertRaises(builder.Invalid):
                builder.report_sheets(data)

    def test_research_dates_sources_and_lossless_url_wrapping(self):
        data = packet()
        source = data["discovery"]["research"][0]
        for change in (dict(checked="2026-02-30"), dict(checked="20261206"),
                       dict(url="https://author:secret@example.org/reference"), dict(url="file:///private/notes")):
            data["discovery"]["research"] = [dict(source, **change)]
            with self.subTest(change=change), self.assertRaises(builder.Invalid):
                builder.report_sheets(data)
        from reportlab.pdfbase import pdfmetrics
        long_url = "https://www.w3.org/TR/user-timing-3/#dom-performance-measure-measurename-startoroptions-endmark"
        lines = builder.wrap(pdfmetrics, long_url, "url", 180, builder.REGULAR, 11)
        self.assertGreater(len(lines), 1)
        self.assertEqual("".join(lines), long_url)

    def test_private_and_signed_urls_are_rejected_without_disclosing_the_url(self):
        data = packet()
        source = data["discovery"]["research"][0]
        for url in ("http://localhost/note", "http://intranet/note", "http://metrics.home.arpa/note",
                    "http://metrics.internal/note", "http://127.0.0.1/note", "http://127.1/note",
                    "http://10.20.30.40/note", "http://169.254.10.10/note", "http://[::1]/note",
                    "https://docs.example.org:notaport/note", "https://docs.example.org:99999/note",
                    "https://docs.example.org/ref?sig=private", "https://docs.example.org/ref?X-Amz-Credential=private",
                    "https://docs.example.org/ref?access%5Ftoken=private", "https://docs.example.org/ref#access_token=private"):
            source["url"] = url
            with self.subTest(url=url), self.assertRaises(builder.Invalid) as error:
                builder.report_sheets(data)
            self.assertNotIn(url, str(error.exception))
        source["url"] = "https://www.w3.org:443/TR/user-timing-3/?lang=en&topic=token#methods"
        builder.report_sheets(data)

    def test_grouping_preserves_every_source_in_order_and_fits_the_available_space(self):
        from reportlab.pdfbase import pdfmetrics
        data = packet()
        source = data["discovery"]["research"][0]
        data["discovery"]["research"] = [dict(source, title=f"Source {n}") for n in range(14)]
        planned = builder.report_sheets(data, metrics=pdfmetrics)
        pages = [groups for title, groups, _ in planned if title == "Research source"]
        self.assertTrue(1 < len(pages) < 14)
        self.assertEqual([caption for groups in pages for caption, _, _ in groups],
                         [row["title"] for row in data["discovery"]["research"]])
        for groups in pages:
            self.assertGreaterEqual(builder.page_layout(pdfmetrics, data, "Research source", groups, "")[-1], 9)

    def test_saved_inputs_without_discovery_keep_their_page_plans(self):
        sizes = {"booking-v3.json": 4, "inventory/findings.json": 6, "store-findings.json": 7}
        for path, count in sizes.items():
            data = json.loads((ROOT / "tests" / path).read_text(encoding="utf-8"))
            self.assertEqual(len(builder.report_sheets(data)), count)


if __name__ == "__main__":
    unittest.main()
