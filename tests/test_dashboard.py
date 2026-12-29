"""Check the offline dashboard builder with fictional data."""

import base64
import hashlib
import json
import re
import subprocess
import sys
import tempfile
import unittest
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills" / "web-kpi-system" / "scripts"
sys.path.insert(0, str(SCRIPTS))
import build_dashboard as builder

ITEM = dict(id="A1", version="1", name="Arrivals", category="Demand", unit="visits",
            rule="Count each visit once.", source="Register", action="Check staffing.",
            period="Monday", value="0", check="Match", approval="Pending")
DATA = dict(title="Visits", scope="Front desk", audience="Manager", period="Monday",
            asOf="Tuesday", fictional=True, layout="rows", items=[ITEM])
LAST = dict(period="Monday", value="0")
ENTRY = dict(id="A1", version="1", period="Monday", unit="visits", rule=ITEM["rule"],
             status="Traced", evidence="Local schema", records="PrivateVisits.Arrival",
             calculation="Count distinct arrivals.", read="Use a read-only role.",
             refresh="Daily", test="Compare Monday's report.", next="Check the cutoff.")
SOURCES = dict(scope="Front desk", audience="Manager", period="Monday", asOf="Tuesday", fictional=True, items=[ENTRY])
FEED = dict(current="The desk keeps 1 current list.", source="Read the PrivateArrivalLedger on the server.",
            proposed="Save 1 daily total per permitted desk.", refresh="Run daily after midnight UTC.",
            history="Keep 365 days of daily totals if the owner approves that period.",
            backfill="Only Monday's list survives. Earlier totals are unknown.",
            infrastructure="Reuse the existing report job and its private storage.",
            operations="The desk manager checks the last successful update each morning.",
            verification="Repeat Monday's count. Rerunning the job must leave 1 total.")
ASSESSMENT = dict(FEED, collection="Read the PrivateArrivalBatch to its saved checkpoint.",
                  resultStore="Update one row per desk and day in PrivateDeskHistory.",
                  retrieval="Verify the desk role before reading PrivateDeskTotals.")


class DashboardTests(unittest.TestCase):
    def test_distributed_dashboards_keep_the_license(self):
        license_text = (ROOT / "LICENSE").read_text(encoding="utf-8").strip()
        notice = f"<!--\n{license_text}\n-->"
        for path in (builder.TEMPLATE, *(ROOT / "examples").glob("*.html")):
            with self.subTest(page=path.name):
                head = path.read_text(encoding="utf-8").partition("</head>")[0]
                self.assertIn(notice, head)

    def test_script_policy(self):
        html = builder.TEMPLATE.read_text(encoding="utf-8")
        scripts = re.findall(r"<script>(.*?)</script>", html, re.S)
        self.assertEqual(len(scripts), 1)
        digest = base64.b64encode(hashlib.sha256(scripts[0].encode("utf-8")).digest()).decode()
        self.assertIn("script-src 'sha256-" + digest + "';", html)
        self.assertIn("default-src 'none'", html)

    def test_only_json_changes(self):
        template = builder.TEMPLATE.read_bytes()
        before, _, tail = template.partition(builder.START)
        sample, _, after = tail.partition(builder.END)
        builder.validate(json.loads(sample))
        data = dict(DATA, title="</script><script>alert('&')</script>\u2028\u2029")
        page = builder.render(data, template)
        payload = page.split(builder.START)[1].split(builder.END)[0]
        self.assertEqual(page, before + builder.START + payload + builder.END + after)
        self.assertEqual(json.loads(payload), data)
        self.assertNotIn(sample, page)
        for unsafe in ("<", ">", "&", "\u2028", "\u2029"):
            self.assertNotIn(unsafe.encode(), payload)

    def test_invalid_template(self):
        block = builder.START + b"{}" + builder.END
        for template in (b"", block * 2, builder.START + b"{}<script>code()</script>"):
            with self.assertRaises(ValueError):
                builder.render(DATA, template)

    def test_invalid_fields(self):
        for patch in (dict(title=" "), dict(scope="a" * 501), dict(layout=[]), dict(fictional=1),
                      dict(extra="x"), dict(items=[]), dict(items=[ITEM] * 101), dict(items=[ITEM] * 2)):
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                builder.validate(dict(DATA, **patch))
        for patch in (dict(value=0), dict(value="1e2"), dict(value="7\n"), dict(value="0" * 25),
                      dict(value="Unknown"), dict(value="Late data"), dict(entered=None),
                      dict(value="No eligible records", entered="0"), dict(hidden=True),
                      dict(hidden=0), dict(note="a" * 301), dict(label="a" * 101),
                      dict(approval="Yes"), dict(check=None), dict(extra="x"), dict(id="\ud800")):
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                builder.validate(dict(DATA, items=[dict(ITEM, **patch)]))
        with self.assertRaises(ValueError):
            builder.validate(dict(DATA, items=[{}]))

    def test_distinct_states_and_versions(self):
        items = [ITEM, dict(ITEM, version="2", hidden=True, value="Unknown", check="Unverified"),
                 dict(ITEM, version="3", value="No eligible records", entered=""),
                 dict(ITEM, version="4", value="Late data", entered="-2.5", check="Difference")]
        builder.validate(dict(DATA, items=items))

    def test_display_choices(self):
        self.assertIn("Display  Both", builder.guide_text(DATA))
        for display in ("numbers", "charts", "both"):
            builder.validate(dict(DATA, display=display))
        for display in (None, "", ["numbers"], "pie"):
            with self.assertRaises(ValueError):
                builder.validate(dict(DATA, display=display))

    def test_dashboard_pages_and_optional_measures(self):
        sales = "Sales </script> & returns"
        suggested = dict(ITEM, id="A3", suggested=True, approval="Approved", name="Return visits")
        data = dict(DATA, pages=["Today", sales], items=[ITEM, dict(ITEM, id="A2", page=sales, size="wide"),
                                                        suggested])
        page = builder.render(data, builder.TEMPLATE.read_bytes())
        payload = page.split(builder.START)[1].split(builder.END)[0]
        self.assertEqual(json.loads(payload), data)
        self.assertNotIn(b"<", payload)
        guide = builder.guide_text(data)
        self.assertIn("Page  Today", guide)
        self.assertIn("Page  " + sales, guide)
        self.assertIn("Visibility  Suggested", guide)
        self.assertIn("**Add KPI**", guide)
        self.assertIn("**Set up live data**", guide)
        incomplete = dict(SOURCES, items=[ENTRY, dict(ENTRY, id="A2")])
        with self.assertRaises(builder.Invalid):
            builder.guide_text(data, incomplete)
        optional = dict(ENTRY, id="A3", status="Unknown")
        complete = dict(SOURCES, items=incomplete["items"] + [optional])
        self.assertIn("Source status  Unknown", builder.guide_text(data, complete))
        self.assertNotIn(ENTRY["records"].encode(), page)

    def test_library_preserves_edits_and_skips_duplicates(self):
        shown = dict(ITEM, page="Desk", size="wide", label="Visitors", entered="3", note="Check Wednesday")
        hidden = dict(ITEM, id="A2", hidden=True, page="Week")
        old = dict(ITEM, id="A3", suggested=True)
        data = dict(DATA, pages=["Desk", "Week"], display="numbers", items=[shown, hidden, old])
        fresh = dict(id="A4", version="1", category="Appointments", name="Missed visits",
                     unit="visits", rule="Count no-shows.", source="Calendar", action="Plan reminders.")
        offers = [fresh, fresh, dict(fresh, id="A1", version="2"), dict(fresh, id="A2")]
        result = builder.merge_suggestions(data, offers, retire=["A1", "A2", "A3"])
        self.assertEqual(result["items"][:2], [shown, hidden])
        self.assertEqual(result["items"][2:], [dict(fresh, approval="Pending", period="Monday",
                                                   value="Unknown", check="Unverified",
                                                   suggested=True, newSuggestion=True)])
        self.assertEqual(dict(result, items=[shown, hidden, old]), data)
        self.assertEqual(builder.merge_suggestions(result, offers), result)
        self.assertEqual(builder.merge_suggestions(result, [], retire=["A4"])["items"], [shown, hidden])

    def test_library_rejects_extra_fields_and_invalid_states(self):
        fresh = {key: ITEM[key] for key in builder.SUGGESTION_TEXT}
        for change in (dict(approval="Approved"), dict(note="private"), dict(hidden=False),
                       dict(check="Match"), dict(period=""), dict(value=1), dict(rule=[])):
            with self.subTest(change=change), self.assertRaises(builder.Invalid):
                builder.merge_suggestions(DATA, [dict(fresh, id="B", **change)])
        for change in (dict(suggested=False), dict(approval="Approved"), dict(newSuggestion="true")):
            item = dict(ITEM, id="B", newSuggestion=True, suggested=True)
            with self.subTest(change=change), self.assertRaises(builder.Invalid):
                builder.validate(dict(DATA, items=[ITEM, dict(item, **change)]))

    def test_read_saved_dashboard_discards_input_html(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "saved.html"
            data = dict(DATA, title="</script><img src=x>")
            page = builder.render(data, builder.TEMPLATE.read_bytes())
            path.write_bytes(page + b"<script>untrusted()</script>")
            restored = builder.read_dashboard(path)
            self.assertEqual(restored, data)
            self.assertEqual(builder.render(restored, builder.TEMPLATE.read_bytes()), page)
            for unsafe in (page + page, page.replace(builder.END, b""),
                           page.replace(b"<main>", b"<main data-connected>"),
                           page.replace(b'{"title"', b'{"title":"Duplicate","title"')):
                path.write_bytes(unsafe)
                with self.assertRaises(ValueError):
                    builder.read_dashboard(path)

    def test_page_names_limits_and_placement(self):
        pages = [str(i) for i in range(19)] + ["x" * 50]
        builder.validate(dict(DATA, pages=pages, items=[dict(ITEM, page=pages[-1], size="standard")]))
        builder.validate(dict(DATA, items=[dict(ITEM, page="Overview", suggested=False)]))
        for names in (None, "Sales", [], pages + ["Extra"], [12], [""], [" "], [" Sales"],
                      ["Sales "], ["x" * 51], ["Net sales", "NET  SALES"], ["a\nb"], ["\u200b"]):
            with self.subTest(names=names), self.assertRaises(builder.Invalid):
                builder.validate(dict(DATA, pages=names))
        for patch in (dict(page="Other"), dict(page=None), dict(size="large"), dict(size=[]),
                      dict(suggested=1), dict(suggested="false"), dict(suggested=True, approval="Rejected"),
                      dict(suggested=True, endpoint="private"), dict(suggested=True, dashboardFeed=FEED)):
            with self.subTest(patch=patch), self.assertRaises(builder.Invalid):
                builder.validate(dict(DATA, items=[ITEM, dict(ITEM, id="B1", **patch)]))
        suggestion = dict(ITEM, suggested=True)
        for items in ([suggestion], [suggestion, dict(ITEM, id="A2", hidden=True)]):
            with self.subTest(items=items), self.assertRaises(builder.Invalid):
                builder.validate(dict(DATA, items=items))

    def test_private_guide(self):
        hostile = "First\r\n~~~\n<img src=x>\u2028![link](x)\n~~~"
        item = dict(ITEM, rule=hostile, value="998877", entered="887766",
                    source="PRIVATE SOURCE", note="PRIVATE NOTE")
        data = dict(DATA, display="numbers", items=[item, dict(ITEM, version="2", hidden=True)])
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            source, page, guide = base / "in.json", base / "out.html", base / "IMPLEMENTATION.md"
            source.write_text(json.dumps(data), encoding="utf-8")
            subprocess.run([sys.executable, str(SCRIPTS / "build_dashboard.py"),
                            str(source), str(page), str(guide)], check=True)
            self.assertEqual(page.read_bytes(), builder.render(data, builder.TEMPLATE.read_bytes()))
            lines = guide.read_text(encoding="utf-8").splitlines()
        self.assertEqual(lines.count("~~~text"), 3)
        self.assertEqual(lines.count("~~~"), 3)
        self.assertEqual(lines.count("Source status  Unknown"), 2)
        self.assertEqual(sum(line.startswith("Feed plan  Unknown.") for line in lines), 2)
        self.assertTrue(any(line.startswith("Next check  ") and "records" in line for line in lines))
        self.assertIn("Rule  First ~~~ <img src=x> ![link](x) ~~~", lines)
        for text in ("Role  Manager", "Scope  Front desk", "Period  Monday", "Display  Numbers",
                     "Measure  Arrivals", "Unit  visits", "Approval  Pending", "Check  Match",
                     "Result status  Available",
                     "Version  2", "Visibility  Hidden"):
            self.assertIn(text, lines)
        for private in ("PRIVATE SOURCE", "PRIVATE NOTE", "998877", "887766"):
            self.assertNotIn(private, "\n".join(lines))

    def test_private_source_file(self):
        data = dict(DATA, items=[ITEM, dict(ITEM, hidden=True, version="2")])
        hidden = dict(ENTRY, version="2", status="Partial", evidence="Private\r\n~~~\n![x](uri)\u2028~~~")
        sources = dict(SOURCES, items=[hidden, ENTRY])
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            source, plan = base / "in.json", base / "sources.json"
            page, guide = base / "out.html", base / "IMPLEMENTATION.md"
            source.write_text(json.dumps(data))
            cmd = [sys.executable, str(SCRIPTS / "build_dashboard.py"), str(source), str(page), str(guide), str(plan)]
            valid = json.dumps(sources)
            for bad in ("null", json.dumps(SOURCES), valid.replace('"read":', '"read":"private","read":')):
                plan.write_text(bad)
                result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
                self.assertNotEqual(result.returncode, 0)
                self.assertNotIn(b"private", result.stdout.lower())
                self.assertFalse(page.exists() or guide.exists())
            plan.write_text(valid)
            subprocess.run(cmd, check=True)
            self.assertEqual(page.read_bytes(), builder.render(data, builder.TEMPLATE.read_bytes()))
            self.assertNotIn(b"PrivateVisits", page.read_bytes())
            text = guide.read_text(encoding="utf-8")
        self.assertIn("Test the connection separately.", text)
        self.assertIn("Records and fields  PrivateVisits.Arrival", text)
        self.assertIn("Evidence  Private ~~~ ![x](uri) ~~~", text.splitlines())
        self.assertLess(text.index("Source status  Traced"), text.index("Source status  Partial"))
        with self.assertRaises(ValueError):
            builder.guide_text(data, dict(sources, items=[ENTRY, ENTRY]))

    def test_source_context_and_fields(self):
        for patch in (dict(scope="Other"), dict(audience="Guest"), dict(period="Other"), dict(asOf="Today"), dict(fictional=False),
                      dict(fictional=1), dict(extra="x"), dict(items=[]), dict(items=[ENTRY, ENTRY])):
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                builder.guide_text(DATA, dict(SOURCES, **patch))
        for patch in (dict(id="A2"), dict(version="2"), dict(period="Friday"), dict(unit="people"),
                      dict(rule="Count everything."), dict(status="Ready"), dict(read=None),
                      dict(records="\t"), dict(extra="x"), dict(next="x" * 1501)):
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                builder.guide_text(DATA, dict(SOURCES, items=[dict(ENTRY, **patch)]))
        for key in ENTRY:
            incomplete = ENTRY.copy()
            del incomplete[key]
            with self.subTest(key=key), self.assertRaises(ValueError):
                builder.guide_text(DATA, dict(SOURCES, items=[incomplete]))
        entry = dict(ENTRY, status="Unknown", next="x" * 1500)
        self.assertIn(entry["next"], builder.guide_text(DATA, dict(SOURCES, items=[entry])))

    def test_feed_instructions_follow_the_rule_version_and_stay_private(self):
        data = dict(DATA, items=[ITEM, dict(ITEM, version="2", hidden=True)])
        sources = dict(SOURCES, items=[dict(ENTRY, version="2", dashboardFeed=FEED), ENTRY])
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            source, plan = base / "in.json", base / "sources.json"
            page, guide = base / "out.html", base / "IMPLEMENTATION.md"
            source.write_text(json.dumps(data), encoding="utf-8")
            plan.write_text(json.dumps(sources), encoding="utf-8")
            subprocess.run([sys.executable, str(SCRIPTS / "build_dashboard.py"),
                            str(source), str(page), str(guide), str(plan)], check=True)
            self.assertEqual(page.read_bytes(), builder.render(data, builder.TEMPLATE.read_bytes()))
            self.assertNotIn(b"PrivateArrivalLedger", page.read_bytes())
            text = guide.read_text(encoding="utf-8")
        first, second = text.split("Version  2")
        self.assertIn("Feed plan  Unknown.", first)
        self.assertNotIn(FEED["source"], first)
        for key, label in builder.FEED_LABELS.items():
            self.assertIn(label + "  " + FEED[key], second)
        with self.assertRaises(builder.Invalid):
            builder.render(dict(DATA, items=[dict(ITEM, dashboardFeed=FEED)]), builder.TEMPLATE.read_bytes())

    def test_feed_fields_must_match_the_phase_one_format(self):
        for bad in (None, [], {}, dict(FEED, extra="private"), dict(FEED, history=365),
                    dict(FEED, current=" "), dict(FEED, source="a" * 301),
                    dict(FEED, operations="~~~\nprivate"), dict(FEED, verification="check \u2610"),
                    {key: value for key, value in FEED.items() if key != "backfill"}):
            sources = dict(SOURCES, items=[dict(ENTRY, dashboardFeed=bad)])
            with self.subTest(bad=bad), self.assertRaises(builder.Invalid) as error:
                builder.guide_text(DATA, sources)
            self.assertNotIn("private", str(error.exception))

    def test_mixed_source_assessments_stay_with_their_measures_and_out_of_html(self):
        data = dict(DATA, items=[dict(ITEM, value="Late data", check="Unverified"), dict(ITEM, version="2"),
                                 dict(ITEM, id="B1", hidden=True), dict(ITEM, id="C1")])
        other = dict(ASSESSMENT, collection="Import the independent PrivateTicketBatch.")
        sources = dict(SOURCES, items=[dict(ENTRY, id="C1", dashboardFeed=other),
                                       dict(ENTRY, id="B1"), dict(ENTRY, version="2", dashboardFeed=FEED),
                                       dict(ENTRY, dashboardFeed=ASSESSMENT)])
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            data_file, sources_file = base / "input.json", base / "sources.json"
            page, guide = base / "out.html", base / "guide.md"
            data_file.write_text(json.dumps(data), encoding="utf-8")
            sources_file.write_text(json.dumps(sources), encoding="utf-8")
            subprocess.run([sys.executable, str(SCRIPTS / "build_dashboard.py"), str(data_file), str(page),
                            str(guide), str(sources_file)], check=True)
            html = page.read_bytes()
            result = guide.read_text(encoding="utf-8")
        self.assertEqual(html, builder.render(data, builder.TEMPLATE.read_bytes()))
        for marker in ("PrivateArrivalBatch", "PrivateDeskHistory", "PrivateDeskTotals", "PrivateTicketBatch",
                       "dashboardFeed", "resultStore", "Data Source & Implementation Assessment"):
            self.assertNotIn(marker.encode(), html)
        measures = result.partition("## Save an offline copy")[0]
        sections = re.split(r"^### (.+)$", measures, flags=re.MULTILINE)
        assessment = "Data Source & Implementation Assessment"
        self.assertEqual(sections[1::2], [assessment, "Measure details", "Measure details", assessment])
        first, older, missing, last = sections[2::2]
        self.assertIn("Identifier  A1\nVersion  1", first)
        self.assertIn("Result status  Late data", first)
        self.assertIn("Source and fields  " + ASSESSMENT["source"], first)
        for key, label in builder.ASSESSMENT_LABELS.items():
            self.assertIn(label + "  " + ASSESSMENT[key], first)
            self.assertNotIn(label + "  ", older + missing)
        self.assertIn("Identifier  A1\nVersion  2", older)
        self.assertIn("Feed plan  Unknown.", missing)
        self.assertIn("Visibility  Hidden", missing)
        self.assertIn("Identifier  C1\nVersion  1", last)
        self.assertIn("Result status  Available", last)
        self.assertIn(other["collection"], last)
        self.assertNotIn(other["collection"], first + older + missing)
        for mismatch in (dict(audience="Guest"), dict(scope="Other desk")):
            with self.subTest(mismatch=mismatch), self.assertRaises(builder.Invalid):
                builder.guide_text(data, dict(sources, **mismatch))

    def test_assessment_requires_exact_versioned_fields(self):
        builder.check_dashboard_feed(FEED)
        builder.check_dashboard_feed(ASSESSMENT, builder.FEED_LABELS_V2)
        with self.assertRaises(builder.Invalid):
            builder.check_dashboard_feed(ASSESSMENT)
        with self.assertRaises(builder.Invalid):
            builder.check_dashboard_feed(FEED, builder.FEED_LABELS_V2)
        bad_plans = [{key: value for key, value in ASSESSMENT.items() if key != omitted}
                     for omitted in builder.ASSESSMENT_LABELS]
        bad_plans.extend([dict(ASSESSMENT, resultStore=""), dict(ASSESSMENT, retrieval=["PRIVATE"]),
                          dict(ASSESSMENT, collection="PRIVATE\n### Additional section"),
                          dict(ASSESSMENT, extra="PRIVATE")])
        for bad in bad_plans:
            with self.subTest(bad=bad), self.assertRaises(builder.Invalid) as error:
                builder.guide_text(DATA, dict(SOURCES, items=[dict(ENTRY, dashboardFeed=bad)]))
            self.assertNotIn("PRIVATE", str(error.exception))

    def test_long_instructions_cannot_close_the_guide_block(self):
        instructions = "Confirm the fields. " * 4 + "~~~\n![image](private)\n~~~ " * 10
        entry = dict(ENTRY, records=instructions)
        lines = builder.guide_text(DATA, dict(SOURCES, items=[entry])).splitlines()
        self.assertEqual(lines.count("~~~text"), 2)
        self.assertEqual(lines.count("~~~"), 2)
        for line in lines:
            if "![image]" in line:
                self.assertTrue(line.startswith(("Records and fields  ", "    | ")))

    def test_cli_guide_collisions(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            source = base / "in.json"
            source.write_text(json.dumps(DATA))
            existing = base / "existing.md"
            existing.write_text("Keep this file.")
            command = [sys.executable, str(SCRIPTS / "build_dashboard.py"), str(source)]
            for page, guide in (("out.html", "existing.md"), ("existing.md", "out.md"),
                                ("out.md", "out.md"), ("out.html", "guide.html")):
                result = subprocess.run(command + [str(base / page), str(base / guide)], stderr=subprocess.PIPE)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(set(base.iterdir()), {source, existing})
                self.assertEqual(existing.read_text(), "Keep this file.")

    def test_series_preserves_text_precision_and_order(self):
        points = [dict(period="</script><script>alert('&')</script>\u2028\u2029",
                       value="-9007199254740993.000001"),
                  dict(period="Friday", value="Unknown"),
                  dict(period="Saturday", value="No eligible records"),
                  dict(period="Sunday", value="Late data"), LAST]
        item = dict(ITEM, version="2", series=points, entered="1")
        data = dict(DATA, items=[ITEM, item])
        page = builder.render(data, builder.TEMPLATE.read_bytes())
        payload = page.split(builder.START)[1].split(builder.END)[0]
        self.assertEqual(json.loads(payload), data)
        for unsafe in ("<", ">", "&", "\u2028", "\u2029"):
            self.assertNotIn(unsafe.encode(), payload)

    def test_comparisons_respect_units_coverage_and_precision(self):
        def explanation(previous="70", value="60", **options):
            points = [dict(period="April", value="21"), dict(period="May", value=previous),
                      dict(period="June", value=value)]
            item = dict(ITEM, period="June", series=points, value=value, unit="%", comparePrevious=True)
            item.update(options)
            page = builder.render(dict(DATA, items=[item]), builder.TEMPLATE.read_bytes())
            saved = json.loads(page.split(builder.START)[1].split(builder.END)[0])["items"][0]
            return saved.get("changeText") or saved.get("meaning")

        self.assertIn("Down 10 percentage points", explanation())
        self.assertIn("Up 1 percentage point from", explanation("0", "1"))
        self.assertIn("No change", explanation("0.00", "0"))
        self.assertIn("Up 0.01 USD", explanation("9007199254740993.08", "9007199254740993.09", unit="USD"))
        self.assertIn("Up by 1 from", explanation("1", "2", unit="orders"))
        self.assertEqual(explanation(comparePrevious=False, meaning="Owner note."), "Owner note.")
        for previous in builder.STATUSES:
            self.assertIsNone(explanation(previous))
        for check in ("Unverified", "Difference"):
            self.assertIsNone(explanation(check=check))
        self.assertIsNone(explanation(comparePrevious=False))
        with self.assertRaises(builder.Invalid):
            explanation(comparePrevious="false")

    def test_reopened_dashboard_recomputes_changes_and_removes_stale_text(self):
        template = builder.TEMPLATE.read_bytes()
        def reopen(data):
            page = builder.render(data, template)
            return json.loads(page.split(builder.START)[1].split(builder.END)[0])

        item = dict(ITEM, value="90", comparePrevious=True, period="June",
                    series=[dict(period="May", value="70"), dict(period="June", value="90")])
        data = reopen(dict(DATA, items=[item]))
        for value, check, expected in [("65", "Match", "Down 5 visits from May."),
                                       ("Unknown", "Unverified", None), ("91", "Difference", None)]:
            saved = data["items"][0]
            saved.update(value=value, check=check)
            saved["series"][-1]["value"] = value
            self.assertEqual(reopen(data)["items"][0].get("changeText"), expected)
            self.assertIn("Up 20", saved["changeText"])
        for key in ("series", "comparePrevious"):
            saved.pop(key)
        saved.update(value="65", check="Match")
        self.assertNotIn("May", json.dumps(reopen(data)))

    def test_series_limits_and_chart_choices(self):
        points = [dict(period=str(i).zfill(60), value="0") for i in range(11)]
        for chart in ("bars", "line", "none"):
            for size in (2, 12):
                series = points[:size - 1] + [dict(LAST, value="Late data")]
                item = dict(ITEM, series=series, chart=chart, value="Late data", check="Unverified")
                builder.validate(dict(DATA, items=[item]))

    def test_invalid_series(self):
        first = dict(period="Sunday", value="1")
        for point in (None, {}, dict(period="Sunday"), dict(first, extra=0), dict(first, period=" "),
                      dict(first, period="a" * 61), dict(first, period=" Monday "),
                      dict(first, value=1), dict(first, value="1e3"), dict(first, value="0" * 25)):
            with self.subTest(point=point), self.assertRaises(ValueError):
                builder.validate(dict(DATA, items=[dict(ITEM, series=[point, LAST])]))
        too_many = [dict(first, period=str(i)) for i in range(12)] + [LAST]
        for patch in (dict(chart="none"), dict(chart="pie", series=[first, LAST]),
                      dict(series=None), dict(series=[]), dict(series=[LAST]), dict(series=too_many),
                      dict(series=[first, dict(LAST, period="Tuesday")]),
                      dict(series=[first, dict(LAST, value="0.0")]),
                      dict(value="Unknown", check="Unverified",
                           series=[dict(first, value="Late data"), dict(LAST, value="Unknown")])):
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                builder.validate(dict(DATA, items=[dict(ITEM, **patch)]))

    def test_chart_examples(self):
        guide = (ROOT / "docs" / "CHART-EXAMPLES.md").read_text(encoding="utf-8")
        months = "Jan Feb Mar Apr May Jun".split()
        price = int(re.search(r"priced at (\d+) US dollars", guide)[1])
        fee = int(re.search(r"monthly fee is (\d+) USD", guide)[1])
        rows = {}
        for line in guide.splitlines():
            cells = [cell.strip(" *%") for cell in line.split("|")[1:-1]]
            if len(cells) != 7 or cells[0] == "---":
                continue
            if cells[0] == "Monthly totals":
                self.assertEqual(cells[1:], months)
                continue
            key = cells[0].split(" · ")[0]
            self.assertNotIn(key, rows)
            rows[key] = list(map(int, cells[1:]))

        for i, month in enumerate(months):
            with self.subTest(month=month):
                starts = rows["Eligible checkout starts"][i]
                paid = starts - rows["Unpaid checkouts"][i]
                sales = paid * price - rows["Item discounts (USD)"][i] - rows["Confirmed item refunds (USD)"][i]
                paying = rows["Subscriptions with a settled fee"][i] - rows["Subscriptions with a full refund"][i]
                ads = rows["Settled ad payments (USD)"][i] - rows["Confirmed ad refunds (USD)"][i]
                rate = Fraction(100 * paid, starts)
                self.assertEqual([rows[k][i] for k in ("E1", "E2", "E3")], [paid, sales, rate])
                self.assertEqual([rows[k][i] for k in ("P1", "P2", "P3")], [paying * fee, ads, paying])

        suggestions = {
            "store": {"E4": "Unpaid checkouts", "E5": "Confirmed item refunds (USD)"},
            "service": {"P4": "Subscriptions with a full refund", "P5": "Confirmed ad refunds (USD)"},
        }
        template = builder.TEMPLATE.read_bytes().replace(b"\r\n", b"\n")
        before, tail = template.split(builder.START)
        _, after = tail.split(builder.END, 1)
        for name, ids in (("store", ["E1", "E2", "E3"]), ("service", ["P1", "P2", "P3"])):
            with self.subTest(dashboard=name):
                page = (ROOT / "examples" / (name + ".html")).read_bytes().replace(b"\r\n", b"\n")
                payload = page.split(builder.START)[1].split(builder.END)[0]
                self.assertNotIn(b"<", payload)
                self.assertEqual(page, before + builder.START + payload + builder.END + after)
                data = json.loads(payload, object_pairs_hook=builder.unique_keys)
                builder.validate(data)
                self.assertTrue(data["fictional"])
                self.assertCountEqual([item["id"] for item in data["items"] if not item.get("suggested")], ids)
                self.assertCountEqual([item["id"] for item in data["items"]
                                       if item.get("suggested") and not item.get("newSuggestion")],
                                      suggestions[name])
                new = {item["id"]: item for item in data["items"] if item.get("newSuggestion")}
                if name == "store":
                    source = builder.read_dashboard(ROOT / "tests/store-dashboard.json")
                    self.assertEqual(page, builder.render(source, template))
                    self.assertEqual(set(new), {"R1", "R2"})
                    self.assertEqual((new["R1"]["value"], new["R1"]["check"]), (str(7 - 4), "Match"))
                    self.assertEqual((new["R2"]["value"], new["R2"]["check"]), ("Unknown", "Unverified"))
                else:
                    self.assertFalse(new)
                for item in data["items"]:
                    if item.get("newSuggestion"):
                        self.assertEqual(item["category"], "Returns")
                        self.assertNotIn("series", item)
                        continue
                    self.assertEqual((item["check"], item["approval"]), ("Match", "Pending"))
                    self.assertFalse(item.get("entered") or item.get("hidden") or item.get("chart") == "none")
                    row = suggestions[name].get(item["id"], item["id"])
                    self.assertEqual(item["series"], [dict(period=month + " 2026", value=str(value))
                                                      for month, value in zip(months, rows[row])])

    def test_cli_rejects_duplicates_and_preserves_files(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "in.json"
            page = Path(directory) / "out.html"
            command = [sys.executable, str(SCRIPTS / "build_dashboard.py"), str(source), str(page)]
            valid = json.dumps(DATA)
            for key in ("title", "id"):
                source.write_text(valid.replace(f'"{key}":', f'"{key}":"private","{key}":'))
                result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
                self.assertNotEqual(result.returncode, 0)
                self.assertNotIn(b"private", result.stdout)
                self.assertFalse(page.exists())
            source.write_text(valid)
            subprocess.run(command, check=True)
            original = page.read_bytes()
            source.write_text(json.dumps(dict(DATA, title="Changed")))
            result = subprocess.run(command, stderr=subprocess.PIPE)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(page.read_bytes(), original)


if __name__ == "__main__":
    unittest.main()
