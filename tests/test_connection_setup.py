"""Read fictional setup files and exercise genuine server rendering without network access."""

import json
import sys
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/web-kpi-system/scripts"))
from build_dashboard import START, END, Invalid
from connection_setup import https_reader, read_setup, render_setup


class SetupTests(unittest.TestCase):
    def setUp(self):
        self.account = "private-account"
        self.approved = dict(host="vercel", access="me", refresh="open")
        self.keys = (("W2", "1"), ("W1", "1"), ("S1", "1"))
        rule = dict(category="Work", name="Jobs", unit="jobs", rule="Count each job once.",
                    period="Monday", source="Job report", action="Check staffing.", approval="Approved")
        self.plan = dict(title="Job report", scope="Bookshop", audience="Owner", period="Monday",
                         layout="cards", fictional=True, display="numbers", asOf="Tuesday",
                         items=[dict(rule, id=k, version=v) for k, v in self.keys])
        wishes = dict(page="Overview", size="standard", label="", hidden=False, source="azure")
        self.setup = dict(format="web-kpi-setup-v1", **self.approved, pages=["Overview", "Support", "New"],
                          layout="rows", display="both",
                          items=[dict(wishes, id=k, version=v) for k, v in self.keys])
        self.setup["items"][2].update(source="logs", page="Support", label="Follow up", size="wide")
        self.authorize = Mock(return_value=(self.account, self.plan))
        self.row = dict(account=self.account, period="Monday", asOf="Tuesday", unit="jobs",
                        updated="2026-05-05T00:04:00Z", value="2", comparison="2")
        self.jobs = Mock(return_value={key: self.row for key in self.keys[:2]})
        self.logs = Mock(return_value={self.keys[2]: dict(self.row, value="3")})
        self.registry = {(*pair, "azure"): self.jobs for pair in self.keys[:2]}
        self.registry[(*self.keys[2], "logs")] = self.logs
        self.sources = Mock(return_value=self.registry)

    def page(self, viewer="owner"):
        body, headers = render_setup(viewer, self.authorize, json.dumps(self.setup).encode(), self.sources,
                                     approved=self.approved)
        self.assertIn("no-store", headers["Cache-Control"])
        self.assertIn(b"<main data-connected>", body)
        self.assertNotIn(self.account.encode(), body)
        payload = body.split(START)[1].split(END)[0]
        self.assertNotIn(b"<", payload)
        return json.loads(payload)

    def test_charts_need_permitted_history_and_the_current_result(self):
        self.setup["items"][0]["chart"] = "line"
        self.row["series"] = [dict(period="Sunday", value="1"), dict(period="Monday", value="2")]
        self.assertNotIn("series", self.page()["items"][0])

        def cards():
            body, _ = render_setup("owner", self.authorize, self.setup, self.sources,
                                   approved=self.approved, history_for={self.keys[0]})
            return json.loads(body.split(START)[1].split(END)[0])["items"]

        first, second, _ = cards()
        self.assertEqual(first["chart"], "line")
        self.assertEqual(first["series"], self.row["series"])
        self.assertNotIn("series", second)
        for wrong in (dict(period="Monday", value="7"), dict(period="Monday", value="2", private="omit")):
            self.row["series"][-1] = wrong
            item = cards()[0]
            self.assertEqual(item["value"], "2")
            self.assertNotIn("series", item)
        self.setup["items"][0]["chart"] = "other"
        with self.assertRaises(Invalid):
            cards()

    def test_layout_order_and_hidden_cards_use_the_same_protected_reads(self):
        self.setup["items"][1]["hidden"] = True
        self.setup["items"].reverse()
        self.setup["items"][0]["label"] = "</script><img src=x>"
        data = self.page()
        self.assertEqual(data["pages"], ["Overview", "Support", "New"])
        self.assertEqual(data["layout"], "rows")
        self.assertEqual(data["display"], "both")
        self.assertNotIn("host", data)
        log, hidden, job = data["items"]
        self.assertEqual((log["value"], log["check"], log["page"], log["size"]),
                         ("3", "Difference", "Support", "wide"))
        self.assertEqual(log["label"], self.setup["items"][0]["label"])
        self.assertEqual((hidden["hidden"], hidden["value"], hidden["check"]), (True, "2", "Match"))
        self.assertEqual(job["source"], "Job report")
        self.jobs.assert_called_once_with("owner", self.account, tuple(reversed(self.keys[:2])))
        self.logs.assert_called_once_with("owner", self.account, self.keys[2:])
        self.sources.assert_called_once_with("owner", self.account)
        self.assertNotIn("label", self.plan["items"][2])

    def test_each_refresh_rechecks_access_and_retries_failed_groups(self):
        self.jobs.side_effect = TimeoutError
        self.assertEqual([i["value"] for i in self.page()["items"]], ["Unknown", "Unknown", "3"])
        self.jobs.side_effect = None
        self.row.update(value="0", comparison="0")
        self.assertEqual([i["value"] for i in self.page()["items"]], ["0", "0", "3"])
        self.authorize.return_value = None
        with self.assertRaises(PermissionError):
            self.page()
        with self.assertRaises(PermissionError):
            self.page(None)
        self.assertEqual(self.authorize.call_count, 3)
        self.assertEqual(self.sources.call_count, 2)
        self.assertEqual(self.jobs.call_count, 2)

    def test_preferences_cannot_approve_access_host_or_timing(self):
        for name, changed in [("host", "gcp"), ("refresh", "daily"), ("access", "team")]:
            with self.subTest(name=name), self.assertRaises(PermissionError):
                self.setup[name] = changed
                self.page()
            self.setup[name] = self.approved[name]
        self.sources.assert_not_called()

    def test_reject_unknown_or_missing_rule_before_a_read(self):
        for change in [dict(version="2"), dict(id="other"), dict(id="S1")]:
            with self.subTest(change=change), self.assertRaises((PermissionError, Invalid)):
                self.setup["items"][0].update(change)
                self.page()
            self.setup["items"][0].update(id="W2", version="1")
        self.setup["items"].pop()
        with self.assertRaises(PermissionError):
            self.page()
        self.sources.assert_not_called()

    def test_no_pending_or_suggested_server_rule(self):
        for change in [dict(approval="Pending"), dict(suggested=True)]:
            with self.subTest(change=change), self.assertRaises(Invalid):
                self.plan["items"][0].update(change)
                self.page()
            self.plan["items"][0]["approval"] = "Approved"
        self.sources.assert_not_called()

    def test_missing_source_blocks_all_reads_and_wrong_account_blocks_view(self):
        self.sources.return_value = None
        with self.assertRaises(PermissionError):
            self.page()
        self.sources.return_value = {(*pair, "azure"): self.jobs for pair in self.keys[:2]}
        with self.assertRaises(PermissionError):
            self.page()
        self.jobs.assert_not_called()
        self.sources.return_value = self.registry
        self.logs.return_value = {self.keys[2]: dict(self.row, account="other-account")}
        with self.assertRaises(PermissionError):
            self.page()
        self.logs.return_value = {self.keys[1]: self.row}
        with self.assertRaises(Invalid):
            self.page()

    def test_source_choices_are_independent_of_the_approved_host(self):
        for alias in ("app", "gcp", "vercel", "report", "endpoint"):
            with self.subTest(alias=alias):
                self.setup["items"][2]["source"] = alias
                self.registry[(*self.keys[2], alias)] = self.logs
                self.assertEqual(self.page()["items"][2]["value"], "3")
        self.assertEqual(self.logs.call_count, 5)

    def test_reject_unresolved_and_malformed_setup_or_attempts_to_supply_results(self):
        for raw in [b"{", b"[]", b"x" * 262145, b'{"host":"azure","host":"app"}',
                    dict(self.setup, format="other"), dict(self.setup, host="unsure"),
                    dict(self.setup, pages=["Overview", "overview"]), dict(self.setup, audience="team"),
                    dict(self.setup, endpoint="https://example.invalid/"), dict(self.setup, items=[])]:
            with self.subTest(kind=type(raw)), self.assertRaises(Invalid):
                read_setup(raw)
        for change in [dict(value="7"), dict(source="unsure"), dict(source="https://example.invalid/"),
                       dict(label=[]), dict(hidden=1), dict(page="Missing"), dict(label="line\nbreak"),
                       dict(label="x" * 101), dict(size="big"), dict(token="test"), dict(check="Match")]:
            with self.subTest(field=list(change)), self.assertRaises(Invalid):
                read_setup(dict(self.setup, items=[dict(self.setup["items"][0], **change)]))
        with self.assertRaises(Invalid):
            read_setup(dict(self.setup, items=[dict(self.setup["items"][0], hidden=True)]))

    @patch("connection_setup.HTTPSConnection")
    def test_fixed_secure_get_with_per_request_access_and_no_redirect(self, client):
        auth = Mock(return_value="fictional")
        reader = https_reader("https://reports.example.invalid/totals", auth)
        self.registry[(*self.keys[2], "logs")] = reader
        response = client.return_value.getresponse.return_value
        response.status = 200
        response.headers.get_content_type.return_value = "application/json"
        result = dict(self.row, id="S1", version="1", private="private-example", meaning="private-example")
        response.read.return_value = json.dumps({"items": [result]}).encode()
        page = self.page()
        self.assertNotIn("private-example", str(page))
        self.assertNotIn("fictional", str(page["items"]))
        self.assertEqual(page["items"][2]["value"], "2")
        client.assert_called_once_with("reports.example.invalid", timeout=5)
        auth.assert_called_once_with("owner", self.account)
        self.assertEqual(client.return_value.request.call_args[0], ("GET", "/totals"))
        response.status = 302
        self.assertEqual([i["value"] for i in self.page()["items"]], ["2", "2", "Unknown"])
        self.assertEqual(client.return_value.request.call_count, 2)
        response.status = 403
        with self.assertRaises(PermissionError):
            self.page()
        self.assertEqual(auth.call_count, 3)
        self.assertEqual(client.return_value.close.call_count, 3)
        response.status = 200
        for raw in [b"{", b" " * 262145, b'{"items": {}}']:
            response.read.return_value = raw
            self.assertEqual(self.page()["items"][2]["value"], "Unknown")
        response.read.return_value = json.dumps({"items": [result, result]}).encode()
        with self.assertRaises(Invalid):
            self.page()

    @patch("connection_setup.HTTPSConnection")
    def test_deny_non_https_credentials_in_urls_or_missing_server_access(self, client):
        for url in ["http://example.invalid/", "https://user@example.invalid", "https://example.invalid/?q=1",
                    "https://example.invalid/#fragment", "https://example.invalid:321/", "https:///missing"]:
            with self.subTest(url=url), self.assertRaises(Invalid):
                https_reader(url, Mock())
        self.registry[(*self.keys[2], "logs")] = https_reader("https://example.invalid", Mock(return_value=None))
        with self.assertRaises(PermissionError):
            self.page()
        client.assert_not_called()


if __name__ == "__main__":
    unittest.main()
