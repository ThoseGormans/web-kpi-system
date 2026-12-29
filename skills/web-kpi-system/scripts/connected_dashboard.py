"""Render approved totals for one authenticated app request. See references/connected.md."""

from datetime import datetime
from decimal import Decimal

from build_dashboard import Invalid, TEMPLATE, numeric, render, validate, validate_series


def checked_result(row, account, cutoff, item):
    """Map a protected read to display fields. Never copy a provider row to the page."""
    result = dict(value="Unknown", check="Unverified")
    if row is None:
        return result
    if not isinstance(row, dict) or row.get("account") != account:
        raise PermissionError("The dashboard scope could not be confirmed.")
    if row.get("period") != item["period"] or row.get("unit") != item["unit"]:
        raise Invalid("Check the reporting period and unit.")
    if not row.get("asOf"):
        return result
    updated = row.get("updated")
    if updated:
        if not isinstance(updated, str):
            raise Invalid("Check the last successful update.")
        try:
            stamp = datetime.strptime(updated, "%Y-%m-%dT%H:%M:%SZ")
        except ValueError:
            raise Invalid("Check the last successful update.") from None
        result["updated"] = stamp.strftime("%Y-%m-%d %H:%M:%S UTC")
    if row["asOf"] != cutoff:
        return dict(result, value="Late data")
    value = row.get("value", "Unknown")
    if value in ("Unknown", "Late data"):
        return dict(result, value=value)
    if not updated:
        raise Invalid("Provide the last successful update for this number.")
    result["value"] = value
    if "meaning" in row:
        result["meaning"] = row["meaning"]
    other = row.get("comparison")
    if numeric(value) and numeric(other):
        result["check"] = "Match" if Decimal(value) == Decimal(other) else "Difference"
    elif value == other == "No eligible records":
        result["check"] = "Match"
    elif ((numeric(value) and other == "No eligible records")
          or (numeric(other) and value == "No eligible records")):
        result["check"] = "Difference"
    return result


def render_connected(viewer, authorize, read_totals, *, hidden=(), charts=None):
    """Call trusted server functions for each request. Return HTML bytes and required headers."""
    access = authorize(viewer) if viewer is not None else None
    if not access:
        raise PermissionError("Sign in with an authorized account.")
    account, plan = access
    if not isinstance(account, str) or not account.strip():
        raise PermissionError("A permitted account is required.")

    # Only rule metadata comes from the plan. Never reuse saved numbers or personal edits.
    items = []
    data = dict(plan, items=items)
    for rule in plan["items"]:
        if (rule.get("approval") not in ("Approved", "Kept") or rule.get("suggested")
                or set(rule) & {"entered", "value", "check", "series", "hidden", "note", "meaning",
                                "updated", "comparePrevious", "changeText"}):
            raise Invalid("Use approved definitions without saved results or edits.")
        items.append(dict(rule, value="Unknown", check="Unverified"))
    validate(data)
    requested = {(item["id"], item["version"]): item for item in items}
    if len({key[0] for key in requested}) != len(items):
        raise Invalid("Select only the current version of each measure.")
    hidden = set(hidden)
    if not hidden < requested.keys():
        raise Invalid("Keep at least 1 permitted number visible.")

    try:
        rows = read_totals(viewer, account, tuple(requested))
    except (TimeoutError, ConnectionError):
        rows = {}
    if not isinstance(rows, dict) or not rows.keys() <= requested.keys():
        raise Invalid("The source returned unexpected measures.")
    for key, item in requested.items():
        # A broken reading affects one measure. A failed account check denies the whole page.
        try:
            result = checked_result(rows.get(key), account, plan["asOf"], item)
            validate(dict(data, items=[dict(item, **result)]))
        except (Invalid, UnicodeError):
            item["meaning"] = "The source sent an incomplete or invalid result."
            continue
        item.update(result)
        # Only the authorized reader can supply history. A bad series must not hide a good total.
        if charts and key in charts and numeric(item["value"]) and "series" in rows[key]:
            history = dict(series=rows[key]["series"], chart=charts[key])
            try:
                validate_series(dict(item, **history))
            except (Invalid, UnicodeError):
                continue
            item.update(history)

    # Hiding is a layout preference. Every item must pass the same access and data checks.
    for key in hidden:
        requested[key]["hidden"] = True
    template = TEMPLATE.read_bytes().replace(b"<main>", b"<main data-connected>", 1)
    return render(data, template), {
        "Content-Type": "text/html; charset=utf-8",
        "Cache-Control": "private, no-store",
        "Content-Security-Policy": "frame-ancestors 'none'",
        "Referrer-Policy": "no-referrer",
        "X-Content-Type-Options": "nosniff",
    }
