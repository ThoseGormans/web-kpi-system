"""Check the current Phase 1 business report and its matching technical register."""

import copy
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
SCRIPTS = ROOT / "skills/web-kpi-system/scripts"
BOOKING = ROOT / "tests/booking.json"
sys.path.insert(0, str(SCRIPTS))
import build_phase_one as builder


def pdf_pages(source):
    return [" ".join(page.extract_text().split()) for page in PdfReader(source).pages]


def section(register, heading):
    return register.split("## " + heading + " (", 1)[1].split("\n## ", 1)[0]


class DecisionCardTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(BOOKING.read_text(encoding="utf-8"))

    def test_group_choice_keeps_other_candidates_separate_from_declines(self):
        self.data["starterSet"] = "Essential"
        other = next(c for c in self.data["discovery"]["candidates"] if c.get("offered") is False)
        other["priority"] = "Supporting"
        report = " ".join(pdf_pages(io.BytesIO(builder.render(self.data))))
        register = builder.render_register(self.data).decode()
        for document in (report, register):
            self.assertIn("Essential", document)
            self.assertIn("Outside selected set", document)
            self.assertIn("Owner declined", document)
        cards = section(register, "Decision cards")
        self.assertEqual(cards.count("**Owner choice** · Selected with Essential"),
                         len(self.data["recommendations"]))
        self.assertIn("**Owner choice** · No", cards)
        self.data["starterSet"] = "Everything"
        with self.assertRaises(builder.Invalid):
            builder.render_register(self.data)

    def test_reviewed_choices_retain_the_starter_set_and_approval_status(self):
        self.data["starterSet"] = "Recommended"
        first_page = pdf_pages(io.BytesIO(builder.render(self.data, phase_two=True)))[0]
        register = builder.render_register(self.data, phase_two=True).decode()
        self.assertIn("Recommended", first_page)
        self.assertIn("Reviewed definitions: 2", first_page)
        self.assertIn("Selected with Recommended", register)
        self.assertIn("See the decision log for approvals", register)
        self.assertNotIn("Owner approval pending", first_page + register)

    def test_published_example_reproduces_the_checked_week_and_both_artifacts(self):
        pages = pdf_pages(ROOT / "examples/booking-findings.pdf")
        register = (ROOT / "examples/booking-register.md").read_text(encoding="utf-8")
        self.assertEqual(pages, pdf_pages(io.BytesIO(builder.render(self.data))))
        self.assertEqual(register, builder.render_register(self.data, "booking-register.md").decode("utf-8"))
        evidence = json.loads(BOOKING.with_name("booking-evidence.json").read_text(encoding="utf-8"))
        distinct = {row["bookingKey"]: row["confirmedAt"] for row in evidence["E2"]}
        self.assertEqual(Counter(time[:10] for time in distinct.values()), {"2026-06-02": 1, "2026-06-05": 2})
        self.assertIn("Each date is its first confirmation", evidence["E1"])
        self.assertIn(f"{len(distinct)} confirmed bookings", pages[0])
        self.assertIn("number of attempts is unknown", pages[0])
        self.assertIn("Selected for definition: 2", pages[0])
        self.assertIn("Excluded: 1", pages[0])
        for page in pages:
            self.assertIn("Version " + self.data["version"], page)
            self.assertIn("approval pending", page.lower())
            for private_key in distinct:
                self.assertNotIn(private_key, page)
        self.assertIn("Report version " + self.data["version"], register)
        self.assertIn("approval pending", register.lower())

    def test_each_offer_has_one_business_card_and_only_yes_has_a_technical_definition(self):
        pages = pdf_pages(io.BytesIO(builder.render(self.data)))
        register = builder.render_register(self.data).decode("utf-8")
        cards = section(register, "Decision cards")
        definitions = section(register, "Selected definitions")
        exclusions = section(register, "Excluded recommendations")
        audits = {item["id"]: item for item in self.data["discovery"]["candidates"]}
        selected = {item["id"]: item for item in self.data["recommendations"]}
        for card in self.data["decisionCards"]:
            key, decision, version = card["id"], card["decisionId"], card["version"]
            title = f"{decision} · {audits[key]['title']}"
            with self.subTest(decision=decision, key=key):
                [page] = [page for page in pages if title in page and "Why it matters" in page]
                self.assertIn(f"KPI {key} / Rule version {version}", page)
                self.assertIn("Selected" if key in selected else "Owner declined", page)
                self.assertIn(audits[key]["status"], page)
                self.assertIn(title, cards)
                for field in ("meaning", "track", "example", "filters", "expansions", "audience", "source", "gap"):
                    self.assertIn(card[field], page)
                    self.assertIn(card[field], cards)
                if key in selected:
                    rule = selected[key]
                    [definition] = [p for p in pages if f"{key} · {rule['title']}" in p and "Selected definition" in p]
                    self.assertIn(f"{decision} / Rule version {version}", definition)
                    for field in ("definition", "population", "period", "timezone", "filters", "audience",
                                  "exclusions", "sourceSummary", "gap", "example"):
                        self.assertIn(rule[field], definition)
                        self.assertIn(rule[field], definitions)
                    for field in ("source", "calculation", "test", "implementation"):
                        self.assertIn(rule[field], definitions)
                        self.assertNotIn(rule[field], page)
                        self.assertNotIn(rule[field], definition)
                else:
                    item = next(item for item in self.data["excluded"] if item["id"] == key)
                    self.assertIn(item["reason"], exclusions)
                    self.assertIn(f"{decision} · {key} · {item['title']}", exclusions)
                    self.assertNotIn(item["title"], definitions)
                    self.assertTrue(any(item["reason"] in p and "Excluded recommendations" in p for p in pages))
        self.assertNotIn(audits["B4"]["title"], cards + exclusions + definitions)

    def test_audit_citations_and_business_story_are_traceable_to_their_evidence(self):
        report = " ".join(pdf_pages(io.BytesIO(builder.render(self.data))))
        register = builder.render_register(self.data).decode("utf-8")
        audit = section(register, "Coverage audit")
        for item in self.data["discovery"]["candidates"]:
            for field in ("id", "title", "question", "outcome", "priority", "status", "rule",
                          "source", "coverage", "gap", "decision", "risk"):
                self.assertIn(item[field], audit)
        self.assertIn("Not offered", audit)
        research = section(register, "Research source")
        for row in self.data["discovery"]["research"]:
            citation = research.split("### " + row["title"], 1)[1].split("\n### ", 1)[0]
            for key in ("title", "checked", "definition", "fit"):
                self.assertIn(row[key], report)
            for key in ("checked", "definition", "fit", "url"):
                self.assertIn(row[key], citation)
            self.assertIn(", ".join(row["kpis"]), citation)
        for field in self.data["discovery"]["story"][0].values():
            self.assertIn(field, register)
            self.assertIn(field, report)
        self.assertIn("Unknown venue geography", report)
        self.assertIn(self.data["recommendations"][0]["notes"], register)

    def test_revised_order_and_changed_choices_preserve_decision_ids(self):
        # The earlier review had other offers between dc02 and this card.
        self.data["decisionCards"][2]["decisionId"] = "dc19"
        earlier_register = builder.render_register(self.data).decode("utf-8")
        updated = copy.deepcopy(self.data)
        updated["version"] = "5"
        updated["decisionCards"].reverse()
        for row in updated["recommendations"]:
            updated["excluded"].append(dict(id=row["id"], title=row["title"], reason="Owner postponed this measure."))
        updated["recommendations"] = []
        updated["discovery"]["pageMap"][0].pop("prompt")
        register = builder.render_register(updated).decode("utf-8")
        exclusions = section(register, "Excluded recommendations")
        pages = pdf_pages(io.BytesIO(builder.render(updated)))
        self.assertIn("Selected for definition: 0", pages[0])
        self.assertIn("Excluded: 3", pages[0])
        self.assertNotIn("Draft implementation prompt", register)
        self.assertIn("Report version 5", register)
        for card, decision in zip(updated["decisionCards"], ("dc19", "dc02", "dc01")):
            title = next(item["title"] for item in updated["excluded"] if item["id"] == card["id"])
            self.assertIn(f"{decision} · {card['id']} · {title}", earlier_register)
            self.assertIn(f"{decision} · {card['id']} · {title}", exclusions)
            self.assertTrue(any(f"{decision} · {title}" in page and "Owner declined" in page for page in pages))

    def test_interview_order_survives_technical_grouping_by_category(self):
        # For this case the owner defined their third offer, under the first offer's category.
        card = self.data["decisionCards"][2]
        third = self.data["excluded"].pop()
        audit = self.data["discovery"]["candidates"][2]
        self.data["recommendations"].append(dict(
            id=third["id"], title=third["title"], version=card["version"], category="Bookings",
            status=audit["status"], definition=card["track"], sourceSummary=card["source"], source=audit["source"],
            calculation="Count each page-view record once for the owner's booking form within the week.",
            filters="Reporting week.", implementation="Check coverage before adding the private weekly count.",
            test="Two distinct openings from one visitor give two views.", population="Views of the owner's form.",
            period="Monday through Sunday.", timezone="UTC, chosen by the owner.", audience=card["audience"],
            page="Proposed private booking summary.", exclusions="Exclude other owners' forms.",
            gap=card["gap"], example=card["example"], action=card["meaning"],
        ))
        self.data["discovery"]["pageMap"][0]["kpis"].append(third["id"])
        pages = pdf_pages(io.BytesIO(builder.render(self.data)))
        card_pages = [page for page in pages if "Why it matters" in page]
        self.assertEqual(len(card_pages), 3)
        for page, card in zip(card_pages, self.data["decisionCards"]):
            self.assertIn(card["decisionId"], page)
        settled = [page for page in pages if "Counting rule" in page and "Time zone" in page]
        self.assertEqual(len(settled), 3)
        categories = []
        for page in settled:
            [category] = [name for name in ("Bookings", "Conversion") if f"Category {name}" in page]
            categories.append(category)
        self.assertIn(categories, (["Bookings", "Bookings", "Conversion"], ["Conversion", "Bookings", "Bookings"]))

    def test_conflicting_or_incomplete_decision_records_are_rejected(self):
        for field in ("meaning", "track", "example", "filters", "expansions", "audience", "source", "gap"):
            data = copy.deepcopy(self.data)
            del data["decisionCards"][-1][field]  # A No answer still needs the card the owner saw.
            with self.subTest(missing=field), self.assertRaises(builder.Invalid):
                builder.report_sheets(data)
        for changes in ({"decisionId": "dc00"}, {"decisionId": "dc1"}, {"decisionId": "DC03"}, {"decisionId": "dc02"},
                        {"id": "B2"}, {"id": "B4"}, {"id": "never offered"}):
            data = copy.deepcopy(self.data)
            data["decisionCards"][-1].update(changes)
            with self.subTest(changes=changes), self.assertRaises(builder.Invalid):
                builder.report_sheets(data)
        for key in ("decisionCards", "recommendations", "excluded"):
            data = copy.deepcopy(self.data)
            data[key].pop()
            with self.subTest(missing_answer_or_card=key), self.assertRaises(builder.Invalid):
                builder.report_sheets(data)
        for field in ("filters", "timezone", "sourceSummary", "calculation"):
            data = copy.deepcopy(self.data)
            del data["recommendations"][0][field]
            with self.subTest(missing_selected_field=field), self.assertRaises(builder.Invalid):
                builder.report_sheets(data)
        self.data["decisionCards"][0]["version"] = "2"
        with self.assertRaises(builder.Invalid):
            builder.render_register(self.data)

    def test_revised_rule_preserves_the_original_offer_and_uses_the_settled_version_in_the_prompt(self):
        original_card = copy.deepcopy(self.data["decisionCards"][1])
        rule = self.data["recommendations"][1]
        for key, value in rule.items():
            rule[key] = value.replace("24 hours", "48 hours")
        rule.update(version="2", revisedFrom="1", notes="The owner extended the completion window to 48 hours.")
        pages = pdf_pages(io.BytesIO(builder.render(self.data)))
        [offer] = [page for page in pages if "dc02 · Booking completion rate" in page and "Why it matters" in page]
        [definition] = [page for page in pages if "B2 · Booking completion rate" in page and "Selected definition" in page]
        self.assertIn("Rule version 1", offer)
        self.assertIn(original_card["track"], offer)
        self.assertIn("Rule version 2", definition)
        self.assertIn("Offered as 1", definition)
        self.assertIn(rule["definition"], definition)
        register = builder.render_register(self.data).decode("utf-8")
        self.assertIn(original_card["track"], section(register, "Decision cards"))
        definitions = section(register, "Selected definitions")
        self.assertIn(rule["notes"], definitions)
        self.assertIn("dc02 · B2 · Booking completion rate · Rule version 2", definitions)
        self.assertIn("KPI-REGISTER.md", definitions)
        self.assertIn("STATUS.md", definitions)
        self.assertIn("B2 (rule 2)", section(register, "Page map"))
        self.assertTrue(any("Page map" in page and "B2 (rule 2)" in page for page in pages))
        self.assertEqual(self.data["decisionCards"][1], original_card)
        for changes in (dict(revisedFrom="3"), dict(version="1"), dict(notes=""), dict(revisedFrom=None),
                        dict(notes=None)):
            data = copy.deepcopy(self.data)
            revised = data["recommendations"][1]
            for key, value in changes.items():
                if value is None:
                    del revised[key]
                else:
                    revised[key] = value
            with self.subTest(changes=changes), self.assertRaises(builder.Invalid):
                builder.report_sheets(data)

    def test_source_limits_audit_gaps_and_unknown_owner_reasons_remain_explicit(self):
        for key in ("journeys", "story", "research"):
            data = copy.deepcopy(self.data)
            data["discovery"][key] = []
            with self.subTest(missing=key), self.assertRaises(builder.Invalid):
                builder.report_sheets(data)
        for group, field in (("research", "definition"), ("research", "kpis"), ("research", "fit"),
                             ("candidates", "question"), ("candidates", "outcome"), ("candidates", "risk")):
            data = copy.deepcopy(self.data)
            del data["discovery"][group][0][field]
            with self.subTest(group=group, missing=field), self.assertRaises(builder.Invalid):
                builder.report_sheets(data)
        for links in ([], ["B1", "B1"], ["missing"]):
            data = copy.deepcopy(self.data)
            data["discovery"]["research"][0]["kpis"] = links
            with self.subTest(links=links), self.assertRaises(builder.Invalid):
                builder.report_sheets(data)
        data = copy.deepcopy(self.data)
        del data["excluded"][0]["reason"]
        with self.assertRaises(builder.Invalid):
            builder.render_register(data)
        data["excluded"][0]["reason"] = "Owner gave no reason."
        data["discovery"].update(research=[], researchLimit="The owner requested review of supplied material only.")
        register = builder.render_register(data).decode("utf-8")
        report = " ".join(pdf_pages(io.BytesIO(builder.render(data))))
        for text in (register, report):
            self.assertIn(data["excluded"][0]["reason"], text)
            self.assertIn(data["discovery"]["researchLimit"], text)

    def test_reviewed_export_keeps_the_phase_two_decisions_and_phase_three_authority(self):
        archive = json.loads((ROOT / "tests/store-findings.json").read_text(encoding="utf-8"))
        with self.assertRaises(builder.Invalid):
            builder.render(archive, phase_two=True)
        with tempfile.TemporaryDirectory() as folder:
            report = Path(folder) / "review.pdf"
            register = Path(folder) / "review.md"
            cli = [sys.executable, "-B", str(SCRIPTS / "build_phase_one.py"), "--phase-2", str(BOOKING), str(report)]
            self.assertNotEqual(subprocess.run(cli, capture_output=True).returncode, 0)
            self.assertFalse(report.exists())
            subprocess.run([*cli, str(register)], capture_output=True, check=True)
            pages = pdf_pages(report)
            self.assertIn("Reviewed definitions: 2", pages[0])
            self.assertTrue(all("Your choices" in page and "Phase 2" not in page for page in pages))
            self.assertTrue(all("Owner approval pending" not in page for page in pages))
            contents = register.read_text(encoding="utf-8")
            self.assertIn("Your tracking list", contents)
            for artifact in (pages[0], contents):
                self.assertIn("Update my dashboard", artifact)
                self.assertIn("Add KPI", artifact)
                self.assertIn("New suggestions", artifact)
                self.assertIn("widget", artifact)
                self.assertIn("Optional", artifact)
                self.assertIn("live dashboard", artifact)
            self.assertNotIn("Update my dashboard", " ".join(pages[1:]))
            self.assertIn("Check my dashboard", contents)
            self.assertIn("owner authorized these local edits", contents)
            self.assertNotIn("Phase 1 stays open", contents)
            for card in self.data["decisionCards"]:
                self.assertIn(card["decisionId"], contents)
            for excluded in self.data["excluded"]:
                self.assertIn(excluded["reason"], contents)

    def test_cli_writes_the_matching_pair_and_preserves_an_existing_output(self):
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder)
            report, register = target / "findings.pdf", target / "register.md"
            cmd = [sys.executable, "-B", str(SCRIPTS / "build_phase_one.py"), str(BOOKING), str(report)]
            self.assertNotEqual(subprocess.run(cmd, capture_output=True).returncode, 0)
            self.assertFalse(report.exists())
            cmd.append(str(register))
            register.write_text("previous register", encoding="utf-8")
            self.assertNotEqual(subprocess.run(cmd, capture_output=True).returncode, 0)
            self.assertEqual(register.read_text(encoding="utf-8"), "previous register")
            self.assertFalse(report.exists())
            register.unlink()
            report.write_bytes(b"previous PDF")
            self.assertNotEqual(subprocess.run(cmd, capture_output=True).returncode, 0)
            self.assertFalse(register.exists())
            self.assertEqual(report.read_bytes(), b"previous PDF")
            report.unlink()
            subprocess.run(cmd, capture_output=True, check=True)
            self.assertEqual(pdf_pages(report), pdf_pages(io.BytesIO(builder.render(self.data))))
            self.assertEqual(register.read_bytes(), builder.render_register(self.data, register.name))


if __name__ == "__main__":
    unittest.main()
