"""Check the fictional inventory calculations and both example files offline."""

import json
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

import demo

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "skills" / "web-kpi-system" / "scripts"))
import build_dashboard as builder


class InventoryTests(unittest.TestCase):
    def setUp(self):
        self.packet = json.loads(demo.FIXTURE.read_text(encoding="utf-8"))

    def changed_example(self):
        with patch.object(demo, "FIXTURE") as fixture:
            fixture.read_text.return_value = json.dumps(self.packet)
            return demo.example()

    def test_dashboard_and_source_checks(self):
        data, sources = demo.example()
        self.assertEqual([(m["value"], m["check"]) for m in data["items"]],
                         [("3", "Match"), ("66.7", "Match"), ("Unknown", "Unverified")])
        self.assertIn("1 distinct export request", data["items"][2]["source"])
        self.assertEqual([m["status"] for m in sources["items"]], ["Traced", "Traced", "Partial"])
        self.assertTrue(all(m["approval"] == "Pending" for m in data["items"]))
        self.assertTrue(data["fictional"])

    def test_matching_object_requires_same_household(self):
        self.packet["inventory"]["rows"].append({"household": "pine", "id": "b", "archived": False})
        self.assertEqual(demo.totals(self.packet)[:2], ("3", "66.7"))
        self.packet["photos"]["rows"].append({"household": "maple", "object": "green"})
        self.assertEqual(demo.totals(self.packet)[:2], ("3", "100.0"))

    def test_empty_and_incomplete_are_different(self):
        self.packet["photos"]["rows"] = []
        self.assertEqual(demo.totals(self.packet)[:2], ("3", "0.0"))
        self.packet["photos"]["complete"] = False
        self.assertEqual(demo.totals(self.packet)[:2], ("3", "Unknown"))
        self.packet["inventory"]["rows"] = []
        self.assertEqual(demo.totals(self.packet)[:2], ("0", "No eligible records"))
        self.packet["inventory"]["complete"] = False
        self.assertEqual(demo.totals(self.packet)[:2], ("Unknown", "Unknown"))

    def test_stale_or_missing_manifest(self):
        self.packet["photos"]["asOf"] = demo.START
        self.assertEqual(demo.totals(self.packet)[:2], ("3", "Unknown"))
        del self.packet["photos"]
        self.assertEqual(demo.totals(self.packet)[:2], ("3", "Unknown"))

    def test_bad_identifiers_cannot_create_photo_matches(self):
        row = self.packet["inventory"]["rows"][2]
        obj = self.packet["photos"]["rows"][3]
        for bad in (None, "", " ", 1, [], {}):
            with self.subTest(bad=bad):
                obj["object"] = bad
                row["photoRefs"] = [bad]
                with self.assertRaises(ValueError):
                    demo.totals(self.packet)
                obj["object"] = "spare"
                with self.assertRaises(ValueError):
                    demo.totals(self.packet)
        del row["photoRefs"]
        self.assertEqual(demo.totals(self.packet)[:2], ("3", "Unknown"))
        row["photoRefs"] = []
        self.assertEqual(demo.totals(self.packet)[:2], ("3", "66.7"))

    def test_required_keys(self):
        for row, key in ((self.packet["inventory"]["rows"][0], "id"),
                         (self.packet["photos"]["rows"][0], "household"),
                         (self.packet["requestLog"][0], "request")):
            with self.subTest(key=key):
                old = row.pop(key)
                with self.assertRaises(ValueError):
                    self.changed_example()
                row[key] = old

    def test_request_times_use_utc_boundaries(self):
        row = self.packet["requestLog"][0]
        self.packet["requestLog"] = [row]
        for time, count in (("2026-05-31T20:00:00-04:00", 1),
                            ("2026-06-01T00:00:00.001Z", 1),
                            ("2026-06-30T23:59:59.999Z", 1),
                            ("2026-06-30T20:00:00-04:00", 0),
                            ("2026-07-01T00:00:00.001Z", 0)):
            with self.subTest(time=time):
                row["time"] = time
                data, _ = self.changed_example()
                self.assertIn(f"{count} distinct export", data["items"][2]["source"])
        row["time"] = "2026-06-01T00:00:00"
        with self.assertRaises(ValueError):
            self.changed_example()

    def test_equivalent_cutoffs_and_missing_data(self):
        for section in ("inventory", "photos", "report"):
            self.packet[section]["asOf"] = "2026-06-30T20:00:00-04:00"
        self.assertEqual(self.changed_example(), demo.example())
        self.packet["inventory"]["complete"] = False
        data, sources = self.changed_example()
        self.assertTrue(all(m["value"] == "Unknown" and m["check"] == "Unverified" for m in data["items"]))
        self.assertEqual([m["status"] for m in sources["items"]], ["Traced", "Traced", "Partial"])

    def test_bundled_files(self):
        data, sources = demo.example()
        page = builder.render(data, builder.TEMPLATE.read_bytes()).decode("utf-8")
        guide = builder.guide_text(data, sources)
        examples = ROOT / "examples"
        for name, text in (("inventory.html", page), ("inventory-guide.md", guide)):
            expected = (examples / name).read_text(encoding="utf-8")
            self.assertEqual(text.replace("\r\n", "\n"), expected, name)
        for private in ("snapshot.json", "/household", "photoRefs", "requestLog"):
            self.assertNotIn(private, page)
            self.assertIn(private, guide)


if __name__ == "__main__":
    unittest.main()
