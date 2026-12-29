"""Connect a reviewed dashboard layout to permitted server reads. See references/connected.md."""

import json
import re
from collections.abc import Mapping
from http.client import HTTPException, HTTPSConnection
from urllib.parse import urlsplit

from build_dashboard import Invalid, fields, unique_keys, validate_pages
from connected_dashboard import render_connected

JSON_LIMIT = 256 * 1024


def _json(raw):
    if not isinstance(raw, (str, bytes)) or len(raw) > JSON_LIMIT:
        raise Invalid("Use a small JSON file.")
    try:
        return json.loads(raw, object_pairs_hook=unique_keys)
    except (ValueError, RecursionError):
        raise Invalid("Check the JSON file.") from None


def read_setup(raw):
    """Read layout choices only. A setup file cannot specify a destination URL or grant access."""
    data = raw if isinstance(raw, dict) else _json(raw)
    fields(data, ("format", "host", "access", "refresh", "layout", "display"), ("pages", "items"))
    if data["format"] != "web-kpi-setup-v1":
        raise Invalid("Use a dashboard setup file.")
    if (data["host"] not in ("app", "azure", "gcp", "vercel", "other")
            or data["access"] not in ("me", "team") or data["refresh"] not in ("open", "daily")):
        raise Invalid("Confirm where to host the dashboard, who can open it and when to update it.")
    if data["layout"] not in ("cards", "rows") or data["display"] not in ("numbers", "charts", "both"):
        raise Invalid("Check the layout and display.")
    validate_pages(data["pages"])
    items = data["items"]
    if not isinstance(items, list) or not 1 <= len(items) <= 100:
        raise Invalid("Choose 1 to 100 numbers.")
    seen = set()
    for item in items:
        fields(item, ("id", "version", "page", "size", "source"), ("hidden", "label"), ("chart",))
        if item["id"] in seen:
            raise Invalid("Select only 1 version of each number.")
        seen.add(item["id"])
        if item["source"] not in ("app", "azure", "gcp", "vercel", "logs", "report", "endpoint"):
            raise Invalid("Choose a source for each number.")
        if (item["page"] not in data["pages"] or item["size"] not in ("standard", "wide")
                or item.get("chart", "bars") not in ("bars", "line", "none")
                or type(item["hidden"]) is not bool or not item["label"].isprintable()):
            raise Invalid("Check the page, size, label and visibility of each number.")
    if all(item["hidden"] for item in items):
        raise Invalid("Keep at least 1 number visible.")
    return data


def _read_groups(viewer, account, registry, selections):
    # Resolve every binding before the first read. A missing permission stops the whole request.
    if not isinstance(registry, Mapping):
        raise PermissionError("Check the permitted sources for this account.")
    groups = {}
    for pair, source in selections.items():
        reader = registry.get((*pair, source))
        if not callable(reader):
            raise PermissionError("Confirm the permitted source for each number.")
        _, pairs = groups.setdefault(id(reader), (reader, []))
        pairs.append(pair)
    totals = {}
    for reader, pairs in groups.values():
        try:
            rows = reader(viewer, account, tuple(pairs))
        except (TimeoutError, ConnectionError):
            continue
        if not isinstance(rows, dict) or not rows.keys() <= set(pairs):
            raise Invalid("The source returned unexpected measures.")
        totals.update(rows)
    return totals


def render_setup(viewer, authorize, setup, sources, *, approved, history_for=()):
    """Apply a saved setup to the current server plan. Never take approval from the file."""
    selections = {}
    hidden = set()
    charts = {}

    def checked_plan(user):
        access = authorize(user)
        if not access:
            return None
        account, plan = access
        prefs = read_setup(setup)
        if approved != {name: prefs[name] for name in ("host", "access", "refresh")}:
            raise PermissionError("Confirm the host, access and update choices with the owner.")
        rules = {(rule["id"], rule["version"]): rule for rule in plan["items"]}
        if len(rules) != len(plan["items"]) or len(rules) != len(prefs["items"]):
            raise PermissionError("Check the selection against the current permitted numbers.")
        items = []
        for card in prefs["items"]:
            key = card["id"], card["version"]
            if key not in rules:
                raise PermissionError("Check the selection against the current permitted numbers.")
            selections[key] = card["source"]
            if key in history_for:
                charts[key] = card.get("chart", "bars")
            if card["hidden"]:
                hidden.add(key)
            items.append(dict(rules[key], page=card["page"], size=card["size"], label=card["label"]))
        return account, dict(plan, items=items, pages=prefs["pages"], layout=prefs["layout"],
                             display=prefs["display"])

    def read(user, account, keys):
        return _read_groups(user, account, sources(user, account), selections)

    return render_connected(viewer, checked_plan, read, hidden=hidden, charts=charts)


def https_reader(url, token_for):
    """Create a read-only adapter for one fixed, trusted HTTPS route on the server."""
    target = urlsplit(url)
    if (target.scheme != "https" or not re.fullmatch(r"[A-Za-z0-9.-]+(?::443)?", target.netloc)
            or not target.hostname or not url.isascii() or not url.isprintable()
            or any(c in url for c in " ?#\\")):
        raise Invalid("Configure a fixed HTTPS reporting route on the server.")

    def read(viewer, account, keys):
        token = token_for(viewer, account)
        if not isinstance(token, str) or not re.fullmatch(r"[A-Za-z0-9._~+/-]+=*", token):
            raise PermissionError("Check the server's read access.")
        connection = HTTPSConnection(target.hostname, timeout=5)
        try:
            connection.request("GET", target.path or "/", headers={
                "Authorization": "Bearer " + token, "Accept": "application/json", "Cache-Control": "no-store"})
            response = connection.getresponse()
            if response.status in (401, 403):
                raise PermissionError("Check the server's read access.")
            if response.status != 200 or response.headers.get_content_type() != "application/json":
                raise ConnectionError("The report is unavailable.")
            payload = _json(response.read(JSON_LIMIT + 1))
        except PermissionError:
            raise
        except (OSError, HTTPException, Invalid):
            raise ConnectionError("The report is unavailable.") from None
        finally:
            connection.close()
        if not isinstance(payload, dict) or not isinstance(payload.get("items"), list):
            raise ConnectionError("Check the report format.")
        rows = {}
        allowed = ("account", "period", "unit", "asOf", "updated", "value", "comparison", "series")
        for row in payload["items"]:
            if not isinstance(row, dict):
                raise ConnectionError("Check the report format.")
            pair = row.get("id"), row.get("version")
            if pair not in keys or pair in rows:
                raise Invalid("Check the measures returned by the report.")
            rows[pair] = {key: row[key] for key in allowed if key in row}
        return rows

    return read
