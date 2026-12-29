"""Exercise repeated maintenance, private review progress and the sample handoff."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills/web-kpi-system/scripts"
sys.path.insert(0, str(SCRIPTS))
import build_dashboard as dashboard
import maintenance
import progress


def entry(version="1", **rules):
    return {"version": version, "rules": rules}


class MaintenanceTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.scope = "shop-qa"
        self.revision = 0
        self.base = {"shop": entry(E1="1", E2="1", E3="1", E4="1", E5="1")}
        self.current = dict(self.base, returns=entry(E5="1", R1="1", R2="1"))

    def save(self, **payload):
        state = progress.checkpoint(self.folder, self.scope, self.revision, payload)
        self.revision = state["revision"]
        return state

    def start(self):
        self.save(phase=7, inventory=self.base, checks={"shop": True})
        self.save(phase=2, decisions={"E1": "yes", "E2": "yes", "E3": "yes"})
        self.save(phase=6, connections={"E1": "connected", "E2": "connected"})
        self.save(connections={"E1": "verified", "E2": "verified"})

    def test_resume_repeat_and_check_only_affected_connections(self):
        self.start()
        new = self.save(phase=7, inventory=self.current)
        self.assertEqual(new["changes"], {"returns": "added"})
        self.assertEqual(new["owner"], "Update my dashboard · 0% reviewed (0 of 1)")
        self.assertEqual(new["connections"]["E1"], "verified")
        self.assertEqual(new["decisions"]["R1"], "open")
        amended = dict(self.current, payments=entry(E1="1"), about=entry())
        self.save(inventory=amended)
        halfway = self.save(checks={"returns": True, "about": True}, paused=True)
        self.assertEqual(halfway["percent"], 66)
        self.assertEqual(halfway["next"], "payments")
        self.assertEqual(progress.checkpoint(self.folder, self.scope), halfway)
        self.assertEqual(self.save(checks={"payments": True})["percent"], 100)
        same = self.save(inventory=amended)
        self.assertIsNone(same["percent"])
        self.assertIn("No changes", same["owner"])
        changed = self.save(inventory=dict(self.current, payments=entry("2", E1="1")))
        self.assertEqual(changed["changes"], {"payments": "changed", "about": "removed"})
        self.assertEqual(changed["decisions"]["E1"], "yes")
        self.assertEqual(changed["connections"], {"E1": "waiting", "E2": "verified", "E3": "waiting"})
        self.assertIn("33% verified", self.save(phase=6)["owner"])

    def test_revise_once_across_pages_and_keep_earlier_choices(self):
        self.start()
        self.save(phase=2, decisions={"E4": "skip", "E5": "later"})
        state = self.save(phase=7, inventory=self.current)
        self.assertEqual(state["later"], ["E5"])
        self.assertEqual(state["decisions"]["E4"], "skip")
        revised = dict(self.current, shop=entry(E1="2", E2="1", E3="1", E4="1", E5="1"))
        result = self.save(inventory=revised)
        self.assertEqual(result["decisions"]["E1"], "open")
        self.assertNotIn("E1", result["connections"])
        self.assertEqual(result["decisions"]["E2"], "yes")
        self.assertEqual(result["total"], 2)
        for change in ({"checks": {"unknown": True}}, {"checks": {"shop": 1}},
                       {"inventory": dict(revised, other=entry(E1="3"))},
                       {"inventory": {"secret": {"version": "1", "rules": {}, "raw": "none"}}},
                       {"inventory": {"../": entry()}}, {"connections": {"R1": "verified"}}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                self.save(**change)
        self.assertEqual(progress.checkpoint(self.folder, self.scope), result)

    def sample(self):
        self.start()
        state = self.save(phase=7, inventory=self.current, checks={"returns": True})
        sample = dashboard.read_json(ROOT / "tests/store-dashboard.json")
        candidates = [{k: v for k, v in item.items() if k in dashboard.ITEM_TEXT + ("value", "check")}
                      for item in sample["items"] if item.get("newSuggestion")]
        sample["items"] = [item for item in sample["items"] if not item.get("newSuggestion")]
        plan = {k: sample[k] for k in dashboard.SOURCE_CONTEXT}
        plan.update(reviewScope=self.scope, revision=self.revision, permitted=state["rules"].copy(), suggestions=candidates)
        return state, sample, plan

    def test_placed_and_hidden_layout_survives_multiple_passes(self):
        state, sample, plan = self.sample()
        sample.update(pages=["Overview", "Team"])
        sample["items"][0].update(page="Team", label="My orders", size="wide", hidden=True)
        updated, review = maintenance.update_sample(state, sample, plan)
        self.assertFalse(review)
        self.assertEqual(updated["items"][:-2], sample["items"])
        self.assertEqual([i["id"] for i in updated["items"][-2:]], ["R1", "R2"])
        self.assertEqual(maintenance.update_sample(state, updated, plan)[0], updated)
        self.assertNotIn("R1", state["connections"])
        card = updated["items"][-2]
        card.pop("newSuggestion")
        card.update(page="Team", suggested=False)
        removed = self.save(inventory=self.base, checks={"returns": True})
        final, review = maintenance.update_sample(removed, updated, dict(plan, revision=self.revision))
        self.assertEqual(review, ["R1"])
        self.assertEqual(final["items"][-1], card)
        self.assertNotIn("R2", [i["id"] for i in final["items"]])

    def test_no_data_or_approval_leaks(self):
        state, sample, plan = self.sample()
        for bad in (dict(plan, revision=0), dict(plan, permitted={}), dict(plan, audience="Different"),
                    dict(plan, reviewScope="different-review"),
                    dict(plan, scope="Different"), dict(plan, suggestions=plan["suggestions"] * 2)):
            with self.assertRaises(ValueError):
                maintenance.update_sample(state, sample, bad)
        with self.assertRaises(ValueError):
            maintenance.update_sample(state, dict(sample, fictional=False), plan)
        self.save(phase=2, decisions={"E4": "later", "E5": "skip", "R1": "later"})
        paused = self.save(phase=7, paused=True)
        with self.assertRaises(ValueError):
            maintenance.update_sample(paused, sample, dict(plan, revision=self.revision))
        active = self.save(paused=False)
        del plan["permitted"]["R2"]
        safe, _ = maintenance.update_sample(active, sample, dict(plan, revision=self.revision))
        self.assertEqual([i["id"] for i in safe["items"]], ["E1", "E2", "E3"])

    def test_adding_one_rule_does_not_reopen_other_results_or_revert_revisions(self):
        self.start()
        growing = {"shop": entry(**self.base["shop"]["rules"], E6="1")}
        active = self.save(phase=7, inventory=growing)
        self.assertEqual(active["connections"]["E1"], "verified")
        self.assertEqual(active["connections"]["E2"], "verified")
        self.save(phase=2, rules={"E1": "2"}, decisions={"E1": "yes"})
        with self.assertRaises(ValueError):
            self.save(phase=7, inventory=growing)
        self.assertEqual(progress.checkpoint(self.folder, self.scope)["rules"]["E1"], "2")
        revised = {"shop": entry(E1="2", E2="1", E3="1", E4="1", E5="1")}
        self.save(phase=7, inventory=revised)
        with self.assertRaises(ValueError):
            self.save(inventory=growing)
        self.assertEqual(self.save(phase=2)["total"], 5)

    def test_only_dependent_checks_reopen_and_declines_stay_closed(self):
        self.start()
        self.save(phase=2, decisions={"E4": "skip", "E5": "later"})
        self.save(phase=4, checks={"E1": True, "E2": True, "access": True})
        changed = {"shop": entry(E2="1", E3="1", E4="2", E5="2")}
        result = self.save(phase=7, inventory=changed)
        self.assertEqual(result["checks"][4], {"E1": False, "E2": True, "access": False})
        self.assertEqual(result["decisions"]["E4"], "skip")
        self.assertEqual(result["later"], ["E5"])
        self.assertEqual(result["connections"]["E1"], "waiting")
        with self.assertRaises(ValueError):
            self.save(phase=6, connections={"E1": "connected"})
        with self.assertRaises(ValueError):
            self.save(phase=2, decisions={"E1": "yes"})
        retired = self.save(phase=2, decisions={"E1": "skip"})
        self.assertNotIn("E1", retired["connections"])
        self.assertEqual(retired["decisions"]["E1"], "skip")

    def test_chosen_library_cards_survive_and_returned_approvals_do_not_grant_access(self):
        state, data, plan = self.sample()
        data["items"][0].update(suggested=True, label="Sales I follow")
        data["items"][3].update(approval="Approved")
        sample, _ = maintenance.update_sample(state, data, plan)
        self.assertEqual(sample["items"][3]["approval"], "Pending")
        self.assertEqual(sample["items"][0]["label"], "Sales I follow")
        self.save(phase=2, decisions={"R1": "yes"})
        current = self.save(phase=7)
        plan["suggestions"][1].update(value="12", check="Match", source="Checked times.")
        updated, _ = maintenance.update_sample(current, sample, dict(plan, revision=self.revision))
        cards = {item["id"]: item for item in updated["items"]}
        self.assertTrue(cards["R1"]["suggested"])
        self.assertFalse(cards["R1"].get("newSuggestion"))
        self.assertEqual(cards["R2"]["value"], "12")

    def command(self, *args, success=True):
        command = [sys.executable, "-B", str(SCRIPTS / "maintenance.py"), *map(str, args)]
        reply = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual(reply.returncode == 0, success, reply.stderr)
        self.assertNotIn("Traceback", reply.stderr)
        if success:
            return json.loads(reply.stdout)

    def test_scan_local_edits_and_new_files_without_running_code(self):
        app = self.folder / "pages"
        app.mkdir()
        (app / "home.tsx").write_text("old version")
        (app / "gone.html").touch()
        (app / ".env").touch()
        (app / "node_modules").mkdir()
        (app / "node_modules/index.js").touch()
        first = self.folder / "first.json"
        self.assertEqual(self.command("scan", app, first)["baseline"], ["gone.html", "home.tsx"])
        (app / "home.tsx").write_text("new version")
        (app / "gone.html").unlink()
        (app / "returns.py").write_text("raise Exception('never run')")
        nxt = self.folder / "second.json"
        change = self.command("scan", app, nxt, "--previous", first)
        self.assertEqual(change, dict(added=["returns.py"], changed=["home.tsx"], removed=["gone.html"]))
        self.assertNotIn("never run", nxt.read_text())
        self.command("scan", app, first, success=False)
        self.command("scan", self.folder, self.folder / "third.json", "--previous", first, success=False)
        (app / ".git").touch()
        self.command("scan", app, app / "inside.json", success=False)

    def test_command_builds_the_store_sample_from_private_review(self):
        state, sample, plan = self.sample()
        source, output = self.folder / "current.html", self.folder / "updated.html"
        source.write_bytes(dashboard.render(sample, dashboard.TEMPLATE.read_bytes()))
        file = self.folder / "plan.json"
        file.write_text(json.dumps(plan))
        args = ("sample", self.folder, self.scope, source, file, output)
        self.assertEqual(self.command(*args), {"added": ["R1", "R2"], "reviewPlaced": []})
        self.assertEqual(dashboard.read_dashboard(output), dashboard.read_dashboard(ROOT / "examples/store.html"))
        self.command(*args, success=False)
        self.assertEqual(progress.checkpoint(self.folder, self.scope), state)


if __name__ == "__main__":
    unittest.main()
