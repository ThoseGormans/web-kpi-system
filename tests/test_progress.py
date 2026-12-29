"""Resume fictional owner reviews and check that incomplete work stays visible."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parents[1] / "skills/web-kpi-system/scripts"
sys.path.insert(0, str(SCRIPTS))
import progress


class ProgressTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name) / "private"
        self.revision = 0

    def save(self, **update):
        result = progress.checkpoint(self.folder, "shop-qa-owner", self.revision, update)
        self.revision += 1
        return result

    def test_page_review_preference_survives_resuming_without_granting_access(self):
        before = self.save(phase=2, rules={"A": "1", "B": "1"}, decisions={"A": "yes"},
                           focus="B", paused=True)
        self.assertFalse(before["pageReviews"])
        on = self.save(pageReviews=True)
        self.assertEqual(on, dict(before, pageReviews=True, revision=2))
        self.assertEqual(progress.checkpoint(self.folder, "shop-qa-owner"), on)
        with self.assertRaises(ValueError):
            progress.checkpoint(self.folder, "other-shop")
        for change in ({"pageReviews": 1}, {"pageReviews": "yes"}, {"pageReviews": True, "phase": 7}):
            with self.assertRaises(ValueError):
                self.save(**change)
        self.assertTrue(self.save(phase=7, inventory={"shop": {"version": "1", "rules": on["rules"]}})["pageReviews"])
        stopped = self.save(pageReviews=False)
        self.assertFalse(stopped["pageReviews"])
        self.assertEqual(stopped["connections"], {"A": "waiting"})
        self.assertEqual(stopped["next"], "shop")
        self.assertFalse(self.save(checks={"shop": True})["pageReviews"])

    def test_resume_after_explanation_and_deferral(self):
        self.save(phase=2, rules={"O1": "1", "C1": "1", "C2": "1"})
        saved = self.save(decisions={"O1": "yes", "C1": "later"}, paused=True)
        state = progress.checkpoint(self.folder, "shop-qa-owner")
        self.assertEqual(state, saved)
        self.assertTrue(state["paused"])
        self.assertEqual((state["step"], state["percent"], state["next"]), ("Choose", 66, "C2"))
        state = self.save(decisions={"C2": "skip"})
        self.assertFalse(state["paused"])
        self.assertEqual((state["percent"], state["later"]), (100, ["C1"]))
        self.assertEqual(state["connections"], {"O1": "waiting"})

    def test_status_and_return_to_a_specific_question(self):
        self.save(phase=2, rules={"privateA": "1", "privateB": "1", "privateC": "1"})
        self.save(decisions={"privateB": "later"}, focus="privateC")
        self.save(paused=True)
        state = progress.checkpoint(self.folder, "shop-qa-owner")
        self.assertEqual(state["next"], "privateC")
        self.assertIn("33% reviewed", state["owner"])
        self.assertIn("1 saved for later", state["breakdown"])
        self.assertNotIn("private", state["owner"])
        self.assertEqual(self.save(decisions={"privateC":"yes"})["next"], "privateA")
        self.assertEqual(self.save(decisions={"privateA":"skip"})["percent"], 100)
        self.assertEqual(self.save(focus="privateB")["next"], "privateB")
        self.assertEqual(self.save(paused=True)["next"], "privateB")
        with self.assertRaises(ValueError):
            self.save(focus="privateC")
        self.assertIsNone(self.save(decisions={"privateB":"skip"})["next"])

    def test_short_progress_keeps_the_recap_and_unfinished_work(self):
        state = self.save(phase=2, rules={"A": "1", "B": "1", "C": "1"})
        self.assertEqual(state["owner"], "Choose · 0% reviewed (0 of 3)")
        self.assertEqual(state["breakdown"], "3 left to review")
        state = self.save(decisions={"A": "yes", "B": "later"})
        self.assertEqual(state["owner"], "Choose · 66% reviewed (2 of 3)")
        self.assertEqual(state["breakdown"], "1 chosen · 1 saved for later · 1 left to review")
        state = self.save(decisions={"C": "skip"})
        self.assertIn("100% reviewed", state["owner"])
        self.assertIn("1 saved for later", state["owner"])
        self.assertEqual(state["breakdown"], "1 chosen · 1 saved for later · 1 skipped")
        self.assertEqual(state["connections"], {"A": "waiting"})
        self.assertEqual(self.save(phase=6)["breakdown"], "")

    def test_resume_prioritizes_work_that_can_continue(self):
        self.save(phase=2, rules={"A":"1","B":"1"}, decisions={"A":"yes","B":"yes"})
        state = self.save(phase=6, connections={"A":"blocked", "B":"connected"})
        self.assertEqual(state["next"], "B")
        self.assertIn("0% verified", state["owner"])
        self.assertIn("1 waiting for help", state["owner"])
        self.assertEqual(len(state["owner"].splitlines()), 1)
        self.assertIn("50% verified", self.save(connections={"B":"verified"})["owner"])

    def test_dashboard_counts_only_checked_connections_for_current_rules(self):
        self.save(phase=2, rules={"A": "1", "B": "2"}, decisions={"A": "yes", "B": "yes"})
        self.save(phase=3, checks={"added": True})
        state = self.save(phase=6, connections={"A": "connected", "B": "blocked"})
        self.assertEqual(state["percent"], 0)
        with self.assertRaises(ValueError):
            self.save(connections={"B": "verified"})
        state = self.save(connections={"A": "verified", "B": "connected"})
        self.assertEqual((state["percent"], state["next"]), (50, "B"))
        self.assertEqual(self.save(connections={"B": "verified"})["percent"], 100)
        self.assertEqual(self.save(connections={"B": "blocked"})["percent"], 50)
        state = self.save(phase=2, rules={"B": "3"})
        self.assertEqual((state["percent"], state["next"]), (50, "B"))
        self.assertEqual(state["connections"], {"A": "verified"})
        self.assertNotIn(3, state["checks"])
        self.assertEqual(self.save(decisions={"B": "yes"})["connections"]["B"], "waiting")

    def test_zero_scope_and_separate_phase_checklists(self):
        for phase in (1, 3, 4, 5):
            self.assertIsNone(self.save(phase=phase)["percent"])
            self.assertEqual(self.save(checks={"first": True, "second": False})["percent"], 50)
        self.assertEqual(self.save(phase=1, checks={"second": True})["percent"], 100)
        self.assertEqual(self.save(phase=5)["percent"], 50)
        self.assertIsNone(self.save(phase=6)["percent"])

    def test_invalid_changes_leave_previous_review_intact(self):
        original = self.save(phase=2, rules={"O1": "1"}, decisions={"O1": "later"})
        for change in ({"phase": True}, {"phase": 7}, {"rules": {"O1": " "}},
                       {"decisions": {"O1": "publish"}}, {"decisions": {"missing": "yes"}},
                       {"phase": 6, "connections": {"O1": "connected"}}, {"notes": "private"},
                       {"phase": 1, "checks": {"first": 1}}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                self.save(**change)
        with self.assertRaises(ValueError):
            progress.checkpoint(self.folder, "other")
        with self.assertRaises(ValueError):
            progress.checkpoint(self.folder, "shop-qa-owner", 0, {"phase": 3})
        operation = "rename" if progress.os.name == "nt" else "link"
        with patch.object(progress.os, operation, side_effect=FileExistsError), self.assertRaises(OSError):
            self.save(decisions={"O1": "skip"})
        self.assertEqual(progress.checkpoint(self.folder, "shop-qa-owner"), original)
        self.assertEqual(len(list(self.folder.iterdir())), 1)

    def test_cli_refuses_ambiguous_data_and_git_directories(self):
        command = [sys.executable, str(SCRIPTS / "progress.py"), str(self.folder),
                   "shop-qa-owner", "--save", "0"]
        def run(payload):
            return subprocess.run(command, input=payload, capture_output=True, text=True)

        self.assertNotEqual(run('{"phase":2,"phase":6}').returncode, 0)
        marker = self.folder.parent / ".git"
        marker.touch()
        self.assertNotEqual(run('{"phase":2}').returncode, 0)
        self.assertFalse(self.folder.exists())
        marker.unlink()
        reply = run('{"phase":2,"rules":{"O1":"1"}}')
        self.assertEqual(reply.returncode, 0, reply.stderr)
        self.assertEqual(json.loads(reply.stdout)["next"], "O1")


if __name__ == "__main__":
    unittest.main()
