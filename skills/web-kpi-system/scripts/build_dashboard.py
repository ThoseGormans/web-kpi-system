"""Build an offline dashboard and an optional private guide."""

import json
import os
import re
import sys
from contextlib import ExitStack
from decimal import Decimal, localcontext
from pathlib import Path
from textwrap import fill

TEMPLATE = Path(__file__).resolve().parents[1] / "assets" / "dashboard.html"
START = b'<script id="dashboard-data" type="application/json">'
END = b"</script>"
ROOT_TEXT = ("title", "scope", "audience", "period", "asOf")
SUGGESTION_TEXT = ("id", "version", "category", "name", "unit", "rule", "source", "action")
ITEM_TEXT = SUGGESTION_TEXT + ("period",)
STATUSES = ("Unknown", "No eligible records", "Late data")
SOURCE_CONTEXT = ("scope", "audience", "period", "asOf")
SOURCE_MEASURE = ("id", "version", "period", "unit", "rule")
SOURCE_LABELS = {"test": "How to test", "next": "Next check", "evidence": "Evidence",
                 "records": "Records and fields", "calculation": "Calculation", "read": "Read access",
                 "refresh": "When to update"}
FEED_LABELS = {
    "current": "Current setup", "source": "Source and fields", "proposed": "Proposed changes",
    "refresh": "Refresh schedule", "history": "History to keep", "backfill": "Past coverage",
    "infrastructure": "Systems needed", "operations": "Who maintains it", "verification": "How to check it",
}
ASSESSMENT_HEADING = "Data Source & Implementation Assessment"
ASSESSMENT_LABELS = {
    "collection": "Collection method", "resultStore": "Result storage", "retrieval": "Dashboard access",
}
FEED_LABELS_V2 = {**FEED_LABELS, **ASSESSMENT_LABELS}
LIMITS = dict.fromkeys(("title", "label", "name", "category", "unit", "id", "version"), 100)
LIMITS["note"] = 300
LIMITS.update(dict.fromkeys(SOURCE_LABELS, 1500))


class Invalid(ValueError):
    """Use only trusted field names in error messages."""


def unique_keys(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise Invalid("Each JSON field name must occur only once per object.")
    return result


def read_json(path):
    data = json.loads(Path(path).read_text(encoding="utf-8-sig"), object_pairs_hook=unique_keys)
    if not isinstance(data, dict):
        raise Invalid("Use a JSON object for each input file.")
    return data


def read_dashboard(path):
    """Read data only. Never reuse a supplied HTML file as the template."""
    path = Path(path)
    if path.suffix.lower() == ".json":
        data = read_json(path)
    elif path.suffix.lower() == ".html":
        page = path.read_bytes()
        before, start, rest = page.partition(START)
        payload, end, _ = rest.partition(END)
        if not start or not end or START in rest or b"<" in payload or b"<main data-connected" in before:
            raise Invalid("Use a saved, editable dashboard copy.")
        data = json.loads(payload.decode("utf-8"), object_pairs_hook=unique_keys)
    else:
        raise Invalid("Use an editable HTML copy or a dashboard JSON file.")
    validate(data)
    return data


def fields(obj, text, other, optional=()):
    if not isinstance(obj, dict):
        raise Invalid("Use a JSON object for each item and each chart point.")
    if set(obj) - set(text + other + optional):
        raise Invalid("Remove fields that the input format does not define.")
    for key in text + other:
        if key not in obj:
            raise Invalid(f"Add the required {key} field.")
    for key in text + ("label", "note", "meaning", "updated", "changeText"):
        if key not in obj:
            continue
        value = obj[key]
        if not isinstance(value, str) or len(value) > LIMITS.get(key, 500):
            raise Invalid(f"Check the type and length of {key}.")
        if key in text and not value.strip():
            raise Invalid(f"Enter text in {key}.")
        value.encode("utf-8")  # Reject unpaired surrogate escapes.


def numeric(value):
    return (isinstance(value, str) and len(value) <= 24
            and re.fullmatch(r"-?[0-9]+(?:\.[0-9]+)?", value) is not None)


def validate_series(item):
    if "comparePrevious" in item:
        if type(item["comparePrevious"]) is not bool or "series" not in item:
            raise Invalid("Use comparePrevious only with a series and set it to true or false.")
    if "series" not in item:
        if "chart" in item:
            raise Invalid("Add a series or remove the chart field.")
        return
    if item.get("chart", "bars") not in ("bars", "line", "none"):
        raise Invalid("Use bars, line, or none for chart.")
    series = item["series"]
    if not isinstance(series, list) or not 2 <= len(series) <= 12:
        raise Invalid("Supply a series of 2 to 12 points.")
    labels = set()
    has_number = False
    for point in series:
        fields(point, ("period",), ("value",))
        label = " ".join(point["period"].split())
        if len(point["period"]) > 60 or label in labels:
            raise Invalid("Give each point a distinct period of up to 60 characters.")
        labels.add(label)
        if numeric(point["value"]):
            has_number = True
        elif point["value"] not in STATUSES:
            raise Invalid("Check the format of each value in the series.")
    if not has_number:
        raise Invalid("Include at least 1 numeric value in the series.")
    if series[-1] != {"period": item["period"], "value": item["value"]}:
        raise Invalid("The last point must match the period and original value of the item.")


def validate_pages(pages):
    if not isinstance(pages, list) or not 1 <= len(pages) <= 20:
        raise Invalid("Include 1 to 20 pages.")
    names = set()
    for page in pages:
        if (not isinstance(page, str) or not 1 <= len(page) <= 50
                or page != page.strip() or not page.isprintable()):
            raise Invalid("Give each page a name of up to 50 characters. Remove spaces at either end.")
        name = " ".join(page.split()).upper()
        if name in names:
            raise Invalid("Give each page a different name.")
        names.add(name)


def validate(data):
    fields(data, ROOT_TEXT, ("fictional", "layout", "items"), ("display", "pages"))
    if not isinstance(data["fictional"], bool) or data["layout"] not in ("cards", "rows"):
        raise Invalid("Check fictional and layout.")
    if data.get("display", "both") not in ("numbers", "charts", "both"):
        raise Invalid("Use numbers, charts, or both for display.")
    pages = data.get("pages", ["Overview"])
    validate_pages(pages)
    items = data["items"]
    if not isinstance(items, list) or not 1 <= len(items) <= 100:
        raise Invalid("Supply a list of 1 to 100 items.")
    seen = set()
    for item in items:
        fields(item, ITEM_TEXT, ("value", "check", "approval"),
               ("label", "note", "meaning", "updated", "entered", "hidden", "series", "chart",
                "comparePrevious", "changeText", "page", "size", "suggested", "newSuggestion"))
        pair = (item["id"], item["version"])
        if pair in seen:
            raise Invalid("Each item must have a unique combination of id and version.")
        seen.add(pair)
        if item.get("page", pages[0]) not in pages:
            raise Invalid("Choose an existing page for each number.")
        if item.get("size", "standard") not in ("standard", "wide"):
            raise Invalid("Use standard or wide for size.")
        for flag in ("hidden", "suggested", "newSuggestion"):
            if not isinstance(item.get(flag, False), bool):
                raise Invalid(f"Set {flag} to true or false.")
        if item.get("newSuggestion") and (not item.get("suggested") or item["approval"] != "Pending"):
            raise Invalid("Offer new suggestions as pending rules in the library.")
        if item["check"] not in ("Match", "Difference", "Unverified"):
            raise Invalid("Use Match, Difference, or Unverified for check.")
        if item["approval"] not in ("Approved", "Kept", "Pending"):
            raise Invalid("Use Approved, Kept, or Pending for approval.")
        value = item["value"]
        if value not in STATUSES and not numeric(value):
            raise Invalid("Check the format of value.")
        if value in ("Unknown", "Late data") and item["check"] == "Match":
            raise Invalid("Do not use Match for Unknown or Late data.")
        entered = item.get("entered", "")
        if entered != "" and (value == "No eligible records" or not numeric(entered)):
            raise Invalid("Check the entered value and the record status.")
        validate_series(item)
    if all(item.get("hidden") or item.get("suggested") for item in items):
        raise Invalid("Show at least 1 number on the dashboard.")


def merge_suggestions(data, suggestions, retire=()):
    """Merge eligible, audience-safe proposals into the library without moving saved cards."""
    validate(data)
    retire = set(retire)
    items = [item for item in data["items"] if not (item.get("suggested") and item["id"] in retire)]
    existing = {item["id"]: index for index, item in enumerate(items)}
    for candidate in suggestions:
        fields(candidate, SUGGESTION_TEXT, (), ("period", "value", "check"))
        item = {"period": data["period"], "value": "Unknown", "check": "Unverified", **candidate,
                "suggested": True, "newSuggestion": True, "approval": "Pending"}
        if item["id"] in existing:
            index = existing[item["id"]]
            prior = items[index]
            if prior.get("newSuggestion") and prior["version"] == item["version"]:
                for field in ("label", "note", "size", "page", "hidden"):
                    if field in prior:
                        item[field] = prior[field]
                items[index] = item
            continue
        existing[item["id"]] = len(items)
        items.append(item)
    updated = dict(data, items=items)
    validate(updated)
    return updated


def change_summary(current, previous, period, unit):
    """Describe two comparable readings without inferring a cause or a relative rate."""
    if not numeric(current) or not numeric(previous):
        return ""
    # Both operands can use 24 characters, with very different decimal places.
    with localcontext() as context:
        context.prec = 50
        delta = Decimal(current) - Decimal(previous)
        amount = format(abs(delta).normalize(), "f")
    if not delta:
        return f"No change since {period}."
    direction = "Up" if delta > 0 else "Down"
    if unit == "%":
        unit = "percentage point" if amount == "1" else "percentage points"
    elif amount == "1":
        return f"{direction} by 1 from {period}."
    return f"{direction} {amount} {unit} from {period}."


def display_item(item):
    # Never carry a generated comparison into a new period or a file without history.
    display = item.copy()
    display.pop("changeText", None)
    if not item.get("comparePrevious"):
        return display
    display.pop("meaning", None)
    previous = item["series"][-2]
    if item["check"] == "Match":
        text = change_summary(item["value"], previous["value"], previous["period"], item["unit"])
        if text:
            display["changeText"] = text
    return display


def render(data, template):
    validate(data)
    before, marker, rest = template.partition(START)
    sample, end, after = rest.partition(END)
    if not marker or not end or START in rest:
        raise Invalid("Check the dashboard template.")
    json.loads(sample)  # Detect a missing end tag before replacing the sample.
    display = dict(data, items=[display_item(item) for item in data["items"]])
    payload = json.dumps(display, ensure_ascii=True, separators=(",", ":"))
    payload = payload.replace("<", r"\u003c").replace(">", r"\u003e").replace("&", r"\u0026")
    return before + marker + payload.encode("ascii") + end + after


def text_block(**entries):
    # Labels and continuation marks prevent input from closing the Markdown fence.
    lines = [fill(" ".join(value.splitlines()), width=86, initial_indent=f"{key}  ",
                  subsequent_indent="    | ", break_long_words=False, break_on_hyphens=False)
             for key, value in entries.items()]
    return "~~~text\n" + "\n".join(lines) + "\n~~~"


def validate_sources(data, sources):
    fields(sources, SOURCE_CONTEXT, ("fictional", "items"))
    if (sources["fictional"] is not data["fictional"]
            or any(sources[key] != data[key] for key in SOURCE_CONTEXT)):
        raise Invalid("Check the role, scope, period, cutoff, and fictional status in both files.")
    measures = {(item["id"], item["version"]): item for item in data["items"]}
    entries = sources["items"]
    if not isinstance(entries, list) or len(entries) != len(measures):
        raise Invalid("Include each measure once in the source file, including hidden and suggested measures.")
    mapped = {}
    for entry in entries:
        fields(entry, SOURCE_MEASURE + tuple(SOURCE_LABELS), ("status",), ("dashboardFeed",))
        pair = (entry["id"], entry["version"])
        if pair in mapped or pair not in measures:
            raise Invalid("Supply 1 source entry for each measure and version.")
        if any(entry[key] != measures[pair][key] for key in SOURCE_MEASURE):
            raise Invalid("Match the period, unit, and counting rule in both files.")
        if entry["status"] not in ("Traced", "Partial", "Unknown"):
            raise Invalid("Use Traced, Partial, or Unknown for the source status.")
        if "dashboardFeed" in entry:
            feed = entry["dashboardFeed"]
            labels = FEED_LABELS_V2 if isinstance(feed, dict) and "collection" in feed else FEED_LABELS
            check_dashboard_feed(feed, labels)
        mapped[pair] = entry
    return mapped


def check_dashboard_feed(feed, labels=FEED_LABELS):
    """Both private builders use the same portable, single-paragraph feed fields."""
    if not isinstance(feed, dict) or feed.keys() != labels.keys():
        raise Invalid("Give the dashboard feed all its required fields and only those fields.")
    for key, value in feed.items():
        if not isinstance(value, str) or not value.strip() or len(value) > 300 or not value.isprintable():
            raise Invalid(f"Use 1 printable paragraph of up to 300 characters in the dashboard feed field {key}.")
        try:
            value.encode("cp1252")
        except UnicodeEncodeError:
            raise Invalid(f"The PDF font cannot show all characters in the dashboard feed field {key}.") from None


def guide_text(data, sources=None):
    validate(data)
    mapped = validate_sources(data, sources) if sources is not None else {}
    has_feed_plan = any("dashboardFeed" in entry for entry in mapped.values())
    has_assessments = any("collection" in entry.get("dashboardFeed", {}) for entry in mapped.values())
    parts = [
        "# Private dashboard guide",
        "**Open your offline copy in a browser.** Pick one number and select **Details** to see how it was counted.",
        "## Phase 7 · Continual KPI monitoring",
        "Ask your assistant, “Check for new KPIs whenever we change a page.” "
        "During that work, the assistant checks what the app records. In the updated copy, open the page you want. "
        "Select **Add KPI → New suggestions**. Select **Add** to place a widget on that page. "
        "To check your existing numbers, ask **Check my dashboard**.",
        "## Optional · Build a live dashboard with AI",
        "Say “Help me build a live dashboard using my current setup.” Your assistant can check your existing "
        "app, sign-in and reports. It can ask for missing details one at a time and show you a plan. "
        "You choose whether to connect your records.",
        "Keep this guide, your dashboard and any setup plan private. The dashboard file includes hidden numbers and suggestions. "
        "Use the sign-in screen for your service. Keep passwords out of chat.",
        text_block(Dashboard=data["title"], Role=data["audience"], Scope=data["scope"],
                   Period=data["period"], Cutoff=data["asOf"], Display=data.get("display", "both").title()),
    ]
    if data["fictional"]:
        parts.append("This example uses fictional data. Use it for practice.")
    pages = data.get("pages", ["Overview"])
    if len(pages) < 20:
        parts.append("Select **Add page** to group related numbers together.")
    if any(item.get("suggested") for item in data["items"]):
        parts.append("Select **Add KPI** to see more numbers. Choose the number you want on the current page.")
    if len(data["items"]) < 100:
        parts.append("For a new number, select **Add KPI**. Select **Create a KPI**. Describe what you want to count.")
    parts.extend([
        "## Compare a result with your records",
        "1. Select **Details** for 1 measure in the dashboard.\n"
        "2. Find the same measure and rule version below.\n"
        "3. If you have the records, repeat the calculation for the same period and group.\n"
        "4. Compare your result with the original result in **Details**.\n"
        "5. If records are missing or the results differ, follow **Next check**.",
        "## Measures",
        "**Pending** means the owner still needs to choose a rule. **Check** applies to the original result. "
        "If you enter a different value, it stays **Unverified**.",
    ])
    if mapped:
        parts.extend([
            "**Source status** tells you what the review found.",
            "- **Traced** means the guide identifies the records, fields, access method, and calculation. Test the connection separately.\n"
            "- **Partial** means the review found a possible source. A field or step is missing.\n"
            "- **Unknown** means the source is unclear.",
        ])
    else:
        parts.append("The source is **Unknown** for each measure. Follow **Next check** to find the records.")
    if has_feed_plan:
        parts.append("The feed plan explains how each measure can receive new data. "
                     "**Past coverage** gives the periods you can use now. "
                     "Check the owner's approval before changing collection, storage, or retention.")
    if has_assessments:
        parts.extend([
            "Before you build a live dashboard, confirm each measure's approved source, calculation, and collection method. "
            "Use the source records to verify a result independently.",
            "If several measures need a shared history, consider storing their permitted summaries together. "
            "The server can return those totals through one application programming interface (API). "
            "Verify the reader's role and account on every request.",
            "After you store a batch of results, record where to resume for that source. This is its checkpoint. "
            "A retry must leave one result per account, measure, rule version, period, and permitted group.",
            "Find each source's cutoff and last successful update. "
            "Mark an affected result **Unknown** for missing evidence or **Late data** for an overdue update. "
            "Keep every result you can still verify.",
        ])
    for item in data["items"]:
        feed_details = {}
        heading = "Measure details"
        if mapped:
            entry = mapped[(item["id"], item["version"])]
            details = {"Source status": entry["status"]}
            details.update({label: entry[key] for key, label in SOURCE_LABELS.items()})
            if "dashboardFeed" in entry:
                feed = entry["dashboardFeed"]
                labels = FEED_LABELS
                if "collection" in feed:
                    heading = ASSESSMENT_HEADING
                    labels = FEED_LABELS_V2
                feed_details = {label: feed[key] for key, label in labels.items()}
        else:
            details = {"Source status": "Unknown",
                       "Next check": "Ask the assistant to find the records and fields for this rule."}
        if not feed_details and (not mapped or has_feed_plan):
            feed_details["Feed plan"] = "Unknown. Ask the measure owner for the current data source and earliest usable period."
        if has_assessments:
            parts.append("### " + heading)
        placement = {"Visibility": "Suggested"}
        if not item.get("suggested"):
            placement = {"Visibility": "Hidden" if item.get("hidden") else "Shown",
                         "Page": item.get("page", pages[0])}
        parts.append(text_block(
            Measure=item["name"], Rule=item["rule"], Unit=item["unit"], Period=item["period"],
            **{"Result status": item["value"] if item["value"] in STATUSES else "Available"},
            Check=item["check"], Approval=item["approval"], **details,
            Identifier=item["id"], Version=item["version"], Category=item["category"],
            **placement, **feed_details,
        ))
    parts.extend([
        "## Save an offline copy",
        "1. Select **Edit dashboard**.\n"
        "2. Select **Edit** beside a number to change it. Clear its checkbox to hide it.\n"
        "3. Select **Apply changes**.\n"
        "4. Select **Save a copy**.\n"
        "5. Open the download to see your edits.",
        "The file shows fixed results. Ask the assistant to update it when you have new totals.",
        "## Share a report or show live results",
        "For a **private report**, name who can read each measure. Ask for a copy with only their permitted data. "
        "Protect that copy with sign-in and access checks.",
        "To prepare a plan for **live results**, select **Set up live data**. Choose where to host the dashboard. "
        "Choose where each number comes from.",
        "Select **Save setup plan**. Keep **KPI-setup.json** private. The download shows a message you can copy "
        "into your chat. After approval, check one refreshed total against your report before connecting the rest.",
        "1. Confirm the rule version and update time for each measure.\n"
        "2. List the server settings and read permissions for the chosen environment.\n"
        "3. After you authorize the connection, verify the user's role and account on the server before each read.\n"
        "4. Send only the permitted totals, their status, and the time of the last successful update.\n"
        "5. Test with local records from 2 accounts.\n"
        "6. Test the display for a failed read (**Unknown**) and a late update (**Late data**).",
        "If the connection needs a secret, give the server access through a protected store such as Azure Key Vault. "
        "Keep the secret out of the browser, files, and chat.",
        "**Before release**, test access and totals for the exact version and environment. Record how to restore the previous version. "
        "Get separate approval to publish, connect a source, or change a secret.",
    ])
    return "\n\n".join(parts) + "\n"


def write_outputs(outputs):
    created = []
    try:
        with ExitStack() as stack:
            streams = []
            for path, content in outputs:
                stream = stack.enter_context(open(path, "xb", opener=lambda p, flags: os.open(p, flags, 0o600)))
                created.append((path, os.fstat(stream.fileno())))
                streams.append((stream, content))
            for stream, content in streams:
                stream.write(content)
    except (OSError, ValueError):
        for path, identity in created:
            if os.path.samestat(identity, path.lstat()):
                path.unlink()
        raise


def main(args):
    if len(args) not in (2, 3, 4):
        print("Run python build_dashboard.py INPUT.json OUTPUT.html [GUIDE.md [SOURCES.json]]")
        return 0 if args in (["-h"], ["--help"]) else 2
    try:
        data = read_json(args[0])
        page = render(data, TEMPLATE.read_bytes())
        outputs = [(Path(args[1]), page)]
        if len(args) >= 3:
            guide = Path(args[2])
            if guide.suffix.lower() != ".md":
                raise Invalid("Use a file name that ends in .md for the guide.")
            sources = read_json(args[3]) if len(args) == 4 else None
            outputs.append((guide, guide_text(data, sources).encode("utf-8")))
        write_outputs(outputs)
    except Invalid as error:
        print(error, file=sys.stderr)
    except FileExistsError:
        print("The output file exists. Select a new file name.", file=sys.stderr)
    except (ValueError, RecursionError):
        print("Check the JSON format and UTF-8 encoding.", file=sys.stderr)
    except OSError:
        print("Check the input, template, and output file paths and permissions.", file=sys.stderr)
    else:
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
