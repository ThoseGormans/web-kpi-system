"""Server integration with fictional records. No web service or credentials required."""

import json
import sys
import unittest
from pathlib import Path
from unittest.mock import Mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/web-kpi-system/scripts"))
from build_dashboard import START, END, Invalid
from connected_dashboard import checked_result, render_connected


def plan():
    rule = dict(id="O1", version="2", category="Sales", name="Paid orders", unit="orders",
                rule="Count once on first payment.", period="June 30", source="Paid orders",
                action="Compare packing slips.", approval="Approved")
    return dict(title="Daily orders", scope="Bookshop", audience="Owner", period="June 30",
                layout="cards", fictional=True, display="numbers", asOf="July 1, 00:00 UTC",
                items=[rule, dict(rule, id="O2", name="Returns", rule="Count returns.", approval="Kept")])


class ConnectedTests(unittest.TestCase):
    def setUp(self):
        self.plan = plan()
        self.account = "internal-account"
        self.access = Mock(return_value=(self.account, self.plan))
        self.row = dict(account=self.account, period="June 30", asOf=self.plan["asOf"], unit="orders",
                        updated="2026-07-01T00:04:00Z", value="2", comparison="2.0")
        self.read = Mock(return_value={("O1", "2"): self.row})

    def page(self):
        html, headers = render_connected("viewer", self.access, self.read)
        self.assertIn("no-store", headers["Cache-Control"])
        self.assertNotIn(self.account.encode(), html)
        self.assertIn(b"<main data-connected>", html)
        payload = html.split(START)[1].split(END)[0]
        self.assertNotIn(b"<", payload)
        return json.loads(payload)["items"]

    def test_each_refresh_checks_access_and_reads_only_selected_rules(self):
        self.assertEqual([x["value"] for x in self.page()], ["2", "Unknown"])
        self.read.assert_called_once_with("viewer", self.account, (("O1", "2"), ("O2", "2")))
        self.row.update(value="0", comparison="0")
        order, missing = self.page()
        self.assertEqual((order["value"], order["check"]), ("0", "Match"))
        self.assertEqual(missing["check"], "Unverified")
        self.access.return_value = None
        with self.assertRaises(PermissionError):
            self.page()
        self.assertEqual(self.access.call_count, 3)
        self.assertEqual(self.read.call_count, 2)

    def test_reject_wrong_scope_or_rule_before_display(self):
        with self.assertRaises(PermissionError):
            render_connected(None, self.access, self.read)
        self.access.assert_not_called()
        self.read.assert_not_called()
        for account in ("another", None):
            with self.subTest(account=account), self.assertRaises(PermissionError):
                self.read.return_value = {("O1", "2"): self.row, ("O2", "2"): dict(self.row, account=account)}
                self.page()
        self.read.return_value = {("O1", "1"): self.row}
        with self.assertRaises(Invalid):
            self.page()

    def test_malformed_provider_text_stays_out_of_errors(self):
        self.row["updated"] = "private-provider-message"
        with self.assertRaises(Invalid) as caught:
            checked_result(self.row, self.account, self.plan["asOf"], self.plan["items"][0])
        self.assertNotIn(self.row["updated"], str(caught.exception))

    def test_one_bad_read_keeps_the_other_total_and_retries_on_refresh(self):
        for patch in ({"period": "May"}, {"unit": "payments"}, {"updated": "yesterday"},
                      {"updated": None}, {"value": "<img>"}, {"value": "2e4"},
                      {"meaning": "x" * 501}, {"meaning": ["invalid"]}):
            with self.subTest(patch=patch):
                bad = dict(self.row, meaning="Do not display this old result.")
                bad.update(patch)
                self.read.return_value = {("O1", "2"): self.row, ("O2", "2"): bad}
                good, failed = self.page()
                self.assertEqual((good["value"], good["check"]), ("2", "Match"))
                self.assertEqual((failed["value"], failed["check"]), ("Unknown", "Unverified"))
                self.assertNotIn("old result", str(failed))
                self.assertNotIn("updated", failed)
                self.read.return_value[("O2", "2")] = dict(self.row, value="0", comparison="0")
                self.assertEqual(self.page()[1]["check"], "Match")

    def test_unavailable_number_never_repeats_a_previous_explanation(self):
        for value in ("Late data", "Unknown"):
            self.row.update(value=value, meaning="Up 2 orders from May.")
            item = self.page()[0]
            self.assertNotIn("meaning", item)
            self.assertEqual(item["check"], "Unverified")

    def test_block_unapproved_or_saved_inputs_before_read(self):
        for patch in ({"approval": "Pending"}, {"entered": "90"}, {"value": "0"},
                      {"hidden": True}, {"note": "local edit"}, {"series": []}, {"changeText": "old"},
                      {"id": "O2", "version": "3"}):
            with self.subTest(patch=patch), self.assertRaises(Invalid):
                self.plan["items"][0] = dict(plan()["items"][0], **patch)
                self.page()
        self.read.assert_not_called()

    def test_safe_explanation_and_independent_check(self):
        text = "</script><script>bad()</script>"
        self.row.update(meaning=text, private="raw", customer="raw")
        item = self.page()[0]
        self.assertEqual((item["meaning"], item["check"]), (text, "Match"))
        self.assertFalse({"private", "customer", "comparison"} & item.keys())
        self.row.update(comparison="1")
        self.assertEqual(self.page()[0]["check"], "Difference")
        self.row.update(value="No eligible records", comparison="0")
        self.assertEqual(self.page()[0]["check"], "Difference")
        self.row.pop("comparison")
        self.assertEqual(self.page()[0]["check"], "Unverified")

    def test_incomplete_late_and_failed_reads_never_become_zero(self):
        self.row.update(asOf="June 30, 00:00 UTC", meaning="Old result")
        item = self.page()[0]
        self.assertEqual((item["value"], item["check"]), ("Late data", "Unverified"))
        self.assertNotIn("meaning", item)
        self.read.side_effect = TimeoutError()
        self.assertEqual([x["value"] for x in self.page()], ["Unknown", "Unknown"])
        self.read.side_effect = PermissionError()
        with self.assertRaises(PermissionError):
            self.page()


if __name__ == "__main__":
    unittest.main()
