"""Check Cedar's weekly read independently of the design proof."""

from base64 import b64encode
from datetime import timedelta, timezone
from email.message import Message
from pathlib import Path
import sqlite3
import sys
import unittest
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
import cedar


WEEK_START = int(cedar.utc_midnight(cedar.FIXTURE_START).timestamp())
WEEK_END = WEEK_START + 7 * 86400
READY = WEEK_END + 86400


class CedarTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        cedar.initialize(self.db)
        cedar.seed_cedar(self.db)

    def read(self, owner=cedar.CEDAR_OWNER, when=cedar.FIXTURE_CLOCK):
        return cedar.read_week(self.db, owner, when)

    def cover(self, owner, starts=True):
        self.db.execute("INSERT OR REPLACE INTO source_coverage VALUES (?, 'confirmations', ?, ?, NULL)",
                        (owner, WEEK_START, READY))
        if starts:
            self.db.execute("INSERT INTO source_coverage VALUES (?, 'starts', ?, ?, NULL)",
                            (owner, WEEK_START, WEEK_END))

    def test_fixture_reports_period_and_source_cutoff(self):
        summary = self.read()
        self.assertEqual(summary.period, "2026-06-01 to 2026-06-07 (UTC)")
        self.assertEqual(summary.bookings.value, "3 bookings")
        self.assertEqual(summary.completion.value, "Unknown")
        page = cedar.render_report(summary)
        for text in (summary.period, "3 bookings", "2026-06-08 00:00 UTC", "Booking-start records are unavailable."):
            self.assertIn(text, page)
        self.assertNotIn("demo-a", page)

    def test_confirmations_count_first_outcome_across_the_week_boundary(self):
        self.cover("other", starts=False)
        self.db.executemany("INSERT INTO confirmation VALUES (?, ?, ?, NULL)", [
            ("cedar", "demo-a", WEEK_START + 86400),
            ("cedar", "earlier", WEEK_START - 1),
            ("cedar", "earlier", WEEK_START),
            ("cedar", "next-week", WEEK_END),
            ("cedar", "first-minute", WEEK_START),
            ("other", "demo-a", WEEK_START - 1),
            ("other", "earlier", WEEK_START),
        ])
        self.assertEqual(self.read().bookings.value, "4 bookings")
        self.assertEqual(self.read("other").bookings.value, "1 booking")
        self.assertEqual(self.read("uncovered").bookings.value, "Unknown")

    def test_completion_counts_distinct_starts_and_the_inclusive_24_hour_cutoff(self):
        self.cover("cedar")
        last_minute = WEEK_END - 60
        self.db.executemany("INSERT INTO booking_start VALUES (?, ?, ?)", [
            ("cedar", "a", WEEK_START),
            ("cedar", "a", WEEK_START + 1),
            ("cedar", "b", last_minute),
            ("cedar", "c", WEEK_START + 2),
            ("cedar", "d", WEEK_START + 3),
            ("cedar", "started-earlier", WEEK_START - 1),
            ("cedar", "started-earlier", WEEK_START + 1),
            ("cedar", "next-week", WEEK_END),
            ("other", "another-owner", WEEK_START),
        ])
        self.db.executemany("INSERT INTO confirmation VALUES (?, ?, ?, ?)", [
            ("cedar", "a-confirmed", WEEK_START + 30, "a"),
            ("cedar", "a-confirmed", WEEK_START + 31, "a"),
            ("cedar", "b-confirmed", last_minute + 86400, "b"),
            ("cedar", "c-late", WEEK_START + 2 + 86401, "c"),
            ("other", "d-other", WEEK_START + 10, "d"),
            ("cedar", "earlier-confirmed", WEEK_START + 60, "started-earlier"),
        ])
        self.assertEqual(self.read().completion.value, "50%")
        self.assertIn("2 of 4 eligible attempts", self.read().completion.freshness)

    def test_rate_waits_for_follow_up_and_complete_outcomes(self):
        self.cover("cedar")
        self.db.execute("INSERT INTO booking_start VALUES ('cedar', 'sample', ?)", (WEEK_START,))
        previous_day = cedar.FIXTURE_CLOCK - timedelta(seconds=1)
        self.assertEqual(self.read(when=previous_day).completion.value, "Unknown")
        self.assertIn("24-hour follow-up", self.read(when=previous_day).completion.freshness)
        self.db.execute("UPDATE source_coverage SET complete_before=? WHERE source='confirmations'", (WEEK_END,))
        self.assertEqual(self.read().bookings.value, "3 bookings")
        self.assertEqual(self.read().completion.value, "Unknown")
        self.assertIn("Confirmation outcomes lack full coverage", self.read().completion.freshness)
        self.db.execute("UPDATE source_coverage SET complete_before=? WHERE source='confirmations'", (READY,))
        self.assertEqual(self.read().completion.value, "0%")

    def test_missing_late_and_complete_empty_confirmations(self):
        self.cover("other")
        summary = self.read("other")
        self.assertEqual(summary.bookings.value, "0 bookings")
        self.assertEqual(summary.completion.value, "No eligible records")
        self.db.execute("UPDATE source_coverage SET covered_from=?, expected_by=? WHERE owner='cedar'",
                        (WEEK_START + 1, READY + 1))
        self.assertEqual(self.read().bookings.value, "Unknown")
        self.assertEqual(self.read(when=cedar.FIXTURE_CLOCK + timedelta(seconds=1)).bookings.value, "Late data")

    def test_partial_source_reports_cutoff_seconds(self):
        self.db.execute("UPDATE source_coverage SET complete_before=? WHERE owner='cedar'", (WEEK_END - 1,))
        reading = self.read().bookings
        self.assertEqual(reading.value, "Unknown")
        self.assertIn("2026-06-07 23:59:59 UTC", reading.freshness)

    def test_rate_rounding_preserves_exact_zero_and_perfect_completion(self):
        self.cover("cedar")
        starts = [f"attempt-{number}" for number in range(2001)]
        self.db.executemany("INSERT INTO booking_start VALUES ('cedar', ?, ?)",
                            [(attempt, WEEK_START) for attempt in starts])
        outcomes = [(f"booking-{attempt}", WEEK_START + 1, attempt) for attempt in starts]
        insert = "INSERT INTO confirmation VALUES ('cedar', ?, ?, ?)"
        self.assertEqual(self.read().completion.value, "0%")
        self.db.execute(insert, outcomes[0])
        self.assertEqual(self.read().completion.value, "<0.1%")
        self.db.executemany(insert, outcomes[1:-1])
        self.assertEqual(self.read().completion.value, ">99.9%")
        self.db.execute(insert, outcomes[-1])
        self.assertEqual(self.read().completion.value, "100%")

    def test_week_follows_utc_and_excludes_open_week(self):
        utc_monday = cedar.FIXTURE_CLOCK - timedelta(days=1)
        local_sunday = utc_monday.astimezone(timezone(-timedelta(hours=7)))
        self.assertEqual(local_sunday.weekday(), 6)
        self.assertEqual(self.read(when=local_sunday).period, "2026-06-01 to 2026-06-07 (UTC)")
        self.assertEqual(self.read(when=utc_monday - timedelta(seconds=1)).period,
                         "2026-05-25 to 2026-05-31 (UTC)")

    def test_handler_authenticates_before_requesting_the_session_owners_data(self):
        handler_type = cedar.owner_handler(self.db, cedar.CEDAR_OWNER, "fixture", lambda: cedar.FIXTURE_CLOCK)
        handler = handler_type.__new__(handler_type)
        handler.headers = Message()
        handler.path = "/"
        handler.reply = Mock()
        with patch.object(cedar, "read_week", wraps=cedar.read_week) as read:
            handler.do_GET()
            handler.reply.assert_called_once_with(401, "Sign in as the Cedar Classes owner.", challenge=True)
            read.assert_not_called()

            handler.reply.reset_mock()
            handler.headers["Authorization"] = "Basic " + b64encode(b"owner:wrong").decode("ascii")
            handler.do_GET()
            self.assertEqual(handler.reply.call_args.args[0], 401)
            read.assert_not_called()

            handler.headers.replace_header("Authorization",
                                           "Basic " + b64encode(b"owner:fixture").decode("ascii"))
            handler.path = "/?owner=other"
            handler.do_GET()
            self.assertEqual(handler.reply.call_args.args[0], 404)
            read.assert_not_called()

            handler.path = "/"
            handler.do_GET()
            handler.do_GET()
            self.assertEqual(read.call_count, 2)
            read.assert_called_with(self.db, cedar.CEDAR_OWNER, cedar.FIXTURE_CLOCK)
            self.assertEqual(handler.reply.call_args.args[0], 200)
            self.assertIn("3 bookings", handler.reply.call_args.args[1])


if __name__ == "__main__":
    unittest.main()
