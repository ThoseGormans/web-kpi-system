"""Build an offline dashboard from a JSON file."""

import json
import re
import sys
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parents[1] / "assets" / "dashboard.html"
START = b'<script id="dashboard-data" type="application/json">'
END = b"</script>"
ROOT_TEXT = ("title", "scope", "audience", "period", "asOf")
ITEM_TEXT = ("id", "version", "category", "name", "unit", "rule", "source", "action", "period")
LIMITS = dict.fromkeys(("title", "label", "name", "category", "unit", "id", "version"), 100)
LIMITS["note"] = 300


class Invalid(ValueError):
    """Use only trusted field names in error messages."""


def unique_keys(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise Invalid("Each JSON field name must occur only once per object.")
    return result


def fields(obj, text, other, optional=()):
    if not isinstance(obj, dict):
        raise Invalid("The dashboard and each item must be JSON objects.")
    if set(obj) - set(text + other + optional):
        raise Invalid("Remove fields that the dashboard format does not define.")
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


def validate(data):
    fields(data, ROOT_TEXT, ("fictional", "layout", "items"))
    if not isinstance(data["fictional"], bool) or data["layout"] not in ("cards", "rows"):
        raise Invalid("Check fictional and layout.")
    items = data["items"]
    if not isinstance(items, list) or not 1 <= len(items) <= 100:
        raise Invalid("Supply a list of 1 to 100 items.")
    seen = set()
    for item in items:
        fields(item, ITEM_TEXT, ("value", "check", "approval"), ("label", "note", "entered", "hidden"))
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
        if value not in ("Unknown", "No eligible records", "Late data") and not numeric(value):
            raise Invalid("Check the format of value.")
        if value in ("Unknown", "Late data") and item["check"] == "Match":
            raise Invalid("Do not use Match for Unknown or Late data.")
        entered = item.get("entered", "")
        if entered != "" and (value == "No eligible records" or not numeric(entered)):
            raise Invalid("Check the entered value and the record status.")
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


def main(args):
    if len(args) != 2:
        print("Run python build_dashboard.py INPUT.json OUTPUT.html")
        return 0 if args in (["-h"], ["--help"]) else 2
    try:
        text = Path(args[0]).read_text(encoding="utf-8-sig")
        data = json.loads(text, object_pairs_hook=unique_keys)
        page = render(data, TEMPLATE.read_bytes())
        with Path(args[1]).open("xb") as output:
            output.write(page)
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
