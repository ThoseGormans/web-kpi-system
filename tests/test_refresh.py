import json
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
import studio
from studio import DAYS, dashboard, refresh


class RefreshTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.path = self.root / "daily.sqlite"
        self.db = sqlite3.connect(self.path)
        self.addCleanup(self.db.close)
        studio.initialize(self.db)
        for scope in ("Studio A", "Studio B"):
            studio.summarize(self.db, scope, DAYS)
        self.plan = studio.plan()

    def read(self):
        return refresh(self.plan, self.path, DAYS[-1], 3)["items"]

    def test_independent_counts_and_late_sync(self):
        self.assertEqual([i["value"] for i in self.read()], ["1", "2", "1"])
        self.db.execute("INSERT INTO activity VALUES ('Studio A', ?, 'confirmation', 'b3', 'b')",
                        (DAYS[1],))
        for _ in range(2):
            studio.summarize(self.db, "Studio A", DAYS)
            self.assertEqual([p["value"] for p in self.read()[0]["series"]], ["1", "1", "1"])
        self.plan["scope"] = "Studio B"
        self.assertEqual([i["value"] for i in self.read()], ["1", "0", "0"])

    def test_missing_partial_and_stale(self):
        with self.db:
            self.db.execute("DELETE FROM kpi_daily WHERE id='L1' AND period=?", (DAYS[2],))
            self.db.execute("UPDATE kpi_daily SET value='Late data' WHERE id='L2' AND period=?", (DAYS[2],))
        booking, logins, accounts = self.read()
        self.assertEqual(booking["series"][1]["value"], "0")
        self.assertEqual(logins["value"], "Unknown")
        self.assertEqual(accounts["value"], "Late data")
        self.assertIn(DAYS[1], accounts["source"])

    def test_scope_role_fictional_version(self):
        for field, value in (("scope", "Other"), ("audience", "Guest"), ("fictional", False)):
            self.plan = studio.plan()
            self.plan[field] = value
            self.assertTrue(all(i["value"] == "Unknown" for i in self.read()))
        self.plan = studio.plan()
        self.plan["items"][0]["version"] = "2"
        self.assertEqual(self.read()[0]["value"], "Unknown")

    def test_edits(self):
        self.plan["items"].reverse()
        self.plan["items"][0].update(entered="99", note="old", label="Reach", hidden=True, check="Difference")
        item = self.read()[0]
        self.assertEqual((item["label"], item["hidden"], item["check"]), ("Reach", True, "Unverified"))
        self.assertFalse({"entered", "note"} & item.keys())

    def test_refresh_discards_stale_results_and_compares_only_with_history(self):
        plan = refresh(self.plan, self.path, DAYS[-1], 3)
        plan["items"][0].update(comparePrevious=True, chart="line", changeText="Up 9",
                                meaning="Ten new bookings", updated="Last week")
        for count, end, has_history in [(1, DAYS[-1], False), (3, "2025-06-06", False),
                                        (2, DAYS[-1], True)]:
            with self.subTest(count=count, end=end):
                result = refresh(plan, self.path, end, count)
                item = result["items"][0]
                self.assertFalse({"updated", "meaning", "changeText"} & item.keys())
                if has_history:
                    self.assertTrue(item["comparePrevious"])
                    self.assertEqual(item["chart"], "line")
                    self.assertEqual([p["value"] for p in item["series"]], ["0", "1"])
                else:
                    self.assertFalse({"series", "chart", "comparePrevious"} & item.keys())

    def test_mismatches(self):
        for field in ("rule", "unit", "approval"):
            self.plan = studio.plan()
            self.plan["items"][0][field] = "Pending"
            with self.assertRaises(dashboard.Invalid):
                self.read()

    def test_json(self):
        self.path = self.root / "export.json"
        row = dict(id="B1", version="1", rule="Count first confirmations.", unit="bookings",
                   period=DAYS[-1], value="4")
        data = dict(scope="Studio A", audience="Owner", fictional=True, rows=[row])
        self.path.write_text(json.dumps(data))
        self.assertEqual(self.read()[0]["value"], "4")
        for change in (dict(rows=[row, row]), dict(scope="Studio B"), dict(rows=[dict(row, value="nan")])):
            self.path.write_text(json.dumps({**data, **change}))
            with self.assertRaises(dashboard.Invalid):
                self.read()

    def test_cli(self):
        folder = self.root / "demo"
        studio.main(folder)
        command = [sys.executable, "-B", studio.SCRIPTS / "refresh_dashboard.py", folder / "plan.json",
                   folder / "daily.sqlite", DAYS[-1], folder / "copy.html", "--days", "3"]
        subprocess.run(command, check=True)
        for ext in ("html", "md"):
            self.assertEqual((folder / ("copy." + ext)).read_bytes(), (folder / ("studio." + ext)).read_bytes())
        self.assertNotEqual(subprocess.run(command, capture_output=True).returncode, 0)

    def test_invalid_windows_and_read_only(self):
        for end, count in (("2099-01-01", 1), ("2025-02-29", 3), (DAYS[2], 13), (DAYS[2], 0)):
            with self.assertRaises(ValueError):
                refresh(self.plan, self.path, end, count)
        self.path = self.root / "missing.sqlite"
        with self.assertRaises(sqlite3.Error):
            self.read()
        self.assertFalse(self.path.exists())


if __name__ == "__main__":
    unittest.main()
