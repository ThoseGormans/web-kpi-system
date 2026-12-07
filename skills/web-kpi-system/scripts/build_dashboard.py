"""Build an offline dashboard and an optional private guide."""

import json
import os
import re
import sys
from contextlib import ExitStack
from pathlib import Path
from textwrap import fill

TEMPLATE = Path(__file__).resolve().parents[1] / "assets" / "dashboard.html"
START = b'<script id="dashboard-data" type="application/json">'
END = b"</script>"
ROOT_TEXT = ("title", "scope", "audience", "period", "asOf")
ITEM_TEXT = ("id", "version", "category", "name", "unit", "rule", "source", "action", "period")
STATUSES = ("Unknown", "No eligible records", "Late data")
SOURCE_CONTEXT = ("scope", "audience", "period", "asOf")
SOURCE_MEASURE = ("id", "version", "period", "unit", "rule")
SOURCE_LABELS = {"evidence": "Evidence", "records": "Records and fields", "calculation": "Calculation",
                 "read": "Read access", "refresh": "When to update", "test": "How to test", "next": "Next check"}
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


def fields(obj, text, other, optional=()):
    if not isinstance(obj, dict):
        raise Invalid("Use a JSON object for each item and each chart point.")
    if set(obj) - set(text + other + optional):
        raise Invalid("Remove fields that the input format does not define.")
    for key in text + other:
        if key not in obj:
            raise Invalid(f"Add the required {key} field.")
    for key in text + ("label", "note"):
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


def validate(data):
    fields(data, ROOT_TEXT, ("fictional", "layout", "items"), ("display",))
    if not isinstance(data["fictional"], bool) or data["layout"] not in ("cards", "rows"):
        raise Invalid("Check fictional and layout.")
    if data.get("display", "both") not in ("numbers", "charts", "both"):
        raise Invalid("Use numbers, charts, or both for display.")
    items = data["items"]
    if not isinstance(items, list) or not 1 <= len(items) <= 100:
        raise Invalid("Supply a list of 1 to 100 items.")
    seen = set()
    for item in items:
        fields(item, ITEM_TEXT, ("value", "check", "approval"),
               ("label", "note", "entered", "hidden", "series", "chart"))
        pair = (item["id"], item["version"])
        if pair in seen:
            raise Invalid("Each item must have a unique combination of id and version.")
        seen.add(pair)
        if not isinstance(item.get("hidden", False), bool):
            raise Invalid("Set hidden to true or false.")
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
    if all(item.get("hidden", False) for item in items):
        raise Invalid("Show at least 1 item.")


def render(data, template):
    validate(data)
    before, marker, rest = template.partition(START)
    sample, end, after = rest.partition(END)
    if not marker or not end or START in rest:
        raise Invalid("Check the dashboard template.")
    json.loads(sample)  # Detect a missing end tag before replacing the sample.
    payload = json.dumps(data, ensure_ascii=True, separators=(",", ":"))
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
        raise Invalid("Include every measure in the source file once. Include hidden measures.")
    mapped = {}
    for entry in entries:
        fields(entry, SOURCE_MEASURE + tuple(SOURCE_LABELS), ("status",))
        pair = (entry["id"], entry["version"])
        if pair in mapped or pair not in measures:
            raise Invalid("Supply 1 source entry for each measure and version.")
        if any(entry[key] != measures[pair][key] for key in SOURCE_MEASURE):
            raise Invalid("Match the period, unit, and counting rule in both files.")
        if entry["status"] not in ("Traced", "Partial", "Unknown"):
            raise Invalid("Use Traced, Partial, or Unknown for the source status.")
        mapped[pair] = entry
    return mapped


def guide_text(data, sources=None):
    validate(data)
    mapped = validate_sources(data, sources) if sources is not None else {}
    parts = [
        "# Private dashboard guide",
        "This optional dashboard is an offline snapshot. Open it in your browser to view or edit the selected KPIs.",
        "For a Phase 6 sample, start with the Phase 1 register. "
        "Use the selected rule versions and the latest implementation and validation results. "
        "A sample can include pending rules when you request a draft.",
        "Keep both files in a private folder. The dashboard includes hidden measures and their history.",
        text_block(Dashboard=data["title"], Role=data["audience"], Scope=data["scope"],
                   Period=data["period"], Cutoff=data["asOf"], Display=data.get("display", "both").title()),
    ]
    if data["fictional"]:
        parts.append("This dashboard uses fictional data. Do not use it for business decisions.")
    parts.extend([
        "## Check your dashboard",
        "1. Open the dashboard file in your browser.\n"
        "2. Select **Details** for each measure.\n"
        "3. Check the original result with an independent calculation for the same period and scope.\n"
        "4. If evidence is missing, follow **Next check** below. Resolve differences before you rely on a result.\n"
        "5. If you own the decision, review each pending rule. Otherwise, ask the owner to review it.",
        "## Measures",
        "The check applies to the original result. Any number you enter remains unverified. "
        "This guide describes the initial dashboard.",
    ])
    if mapped:
        parts.extend([
            "**Traced** means the evidence identifies the records, fields, read method, and calculation. "
            "It does not confirm a working connection.",
            "**Partial** means part of the plan is incomplete. **Unknown** means the source is unclear. "
            "Share this guide only with people who may see the source details.",
        ])
    else:
        parts.append("The source is unmapped for each measure. A matching total cannot identify the source fields.")
    for item in data["items"]:
        if mapped:
            entry = mapped[(item["id"], item["version"])]
            details = {"Source status": entry["status"]}
            details.update({label: entry[key] for key, label in SOURCE_LABELS.items()})
        else:
            details = {"Source status": "Unknown",
                       "Next check": "Ask the assistant to find the records and fields for this rule."}
        parts.append(text_block(
            Measure=item["name"], Identifier=item["id"], Version=item["version"],
            Category=item["category"], Unit=item["unit"], Period=item["period"],
            Visibility="Hidden" if item.get("hidden") else "Shown", Approval=item["approval"],
            Check=item["check"], Result=item["value"] if item["value"] in STATUSES else "Available",
            Rule=item["rule"], **details,
        ))
    parts.extend([
        "## Choose how to use the dashboard",
        "### Keep an offline copy",
        "Choose **Edit dashboard** to change the display. Select **Apply changes**. "
        "Select **Save a copy** to keep your edits.",
        "Open the download to check your edits. Ask the assistant to refresh the dashboard when you have new totals.",
        "### Request a private website",
        "Ask the assistant to plan how to protect the report with sign-in. "
        "Specify who can see each measure. Exclude restricted data from each copy before delivery.",
        "### Request automatic updates",
        "Use the source checks above to plan a connection for each KPI. "
        "Link each server read to the corresponding app page and rule version. "
        "Keep the offline file separate.",
        "1. Confirm the rule, data source, and update schedule for each measure.\n"
        "2. List the read permissions and server settings needed for the selected environment.\n"
        "3. After authorization, use the server to check each user's role and account before each read.\n"
        "4. Return only the permitted totals, their status, and the time of the last successful update.\n"
        "5. Test each calculation with local records, including a missing source and a second account.\n"
        "6. Decide how you will check late or failed updates. Never show zero for a failed read.",
        "Use server settings for the connection. If it needs a secret, use a protected store such as Azure Key Vault. "
        "The browser must never receive that secret.",
        "### Before release",
        "Name the exact app and environment. Agree on how to restore the earlier version if a check fails.",
        "Before release, test access and compare the results with an independent calculation. "
        "Publishing, connecting a source, and storing or changing secrets each require separate approval. "
        "Keep passwords and access keys out of files and chat.",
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
