"""Serve one simulated owner request to setup-browser.cjs over stdin/stdout."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/web-kpi-system/scripts"))
from connection_setup import render_setup


def authorize(viewer):
    if viewer != "owner":
        return None
    plan = dict(title="Repair desk", scope="Test shop", audience="Owner", period="Monday",
                asOf="Tuesday", layout="cards", fictional=True, items=[])
    for key, name, unit in (("W2", "New requests", "requests"), ("W1", "Website report", "entries"),
                            ("S1", "Missing request", "tasks")):
        plan["items"].append(dict(id=key, version="1", name=name, category="Repair", unit=unit,
                                  period="Monday", rule="Count each record once.", source="Test report",
                                  action="Check the work list.", approval="Approved"))
    return "shop-42", plan


def serve(raw, total):
    reads = []

    def row(unit, value):
        return dict(account="shop-42", period="Monday", unit=unit, asOf="Tuesday",
                    updated="2026-05-05T00:10:00Z", value=value, comparison=value)

    def orders(viewer, account, pairs):
        reads.append("orders")
        return {("W2", "1"): row("requests", total), ("W1", "1"): row("entries", "21")}

    def logs(viewer, account, pairs):
        reads.append("logs")
        return {("S1", "1"): row("tasks", "0")}

    def sources(viewer, account):
        if (viewer, account) != ("owner", "shop-42"):
            raise PermissionError
        return {("W2", "1", "azure"): orders, ("W1", "1", "azure"): orders, ("S1", "1", "logs"): logs}

    approved = dict(host="vercel", access="me", refresh="open")
    try:
        body, headers = render_setup("owner", authorize, raw, sources, approved=approved)
    except PermissionError:
        if reads:
            raise AssertionError("An unauthorized source selection reached a reader.")
        return dict(status=403, body="Access denied")
    if sorted(reads) != ["logs", "orders"]:
        raise AssertionError("Expected one read per approved source.")
    return dict(status=200, headers=headers, body=body.decode("utf-8"))


if __name__ == "__main__":
    print(json.dumps(serve(sys.stdin.buffer.read(), sys.argv[1])))
