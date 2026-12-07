"""Prepare 1 fictional household dashboard and its private source map."""

import json
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

FIXTURE = Path(__file__).with_name("snapshot.json")
HOUSEHOLD = "maple"
START = "2026-06-01T00:00:00Z"
CUTOFF = "2026-07-01T00:00:00Z"


def identifier(value):
    if (not isinstance(value, str) or not value or value != value.strip()
            or not value.isprintable()):
        raise ValueError("Check the record identifiers and photo links.")
    return value


def instant(value):
    if not isinstance(value, str):
        raise ValueError("Supply a date and time with a time zone.")
    result = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if result.tzinfo is None:
        raise ValueError("Include a time zone in each timestamp.")
    return result


def snapshot(packet, key):
    part = packet.get(key, {})
    if (part.get("complete") is not True or not part.get("asOf")
            or instant(part["asOf"]) != instant(CUTOFF)
            or not isinstance(part.get("rows"), list)):
        return None
    return [row for row in part["rows"] if identifier(row.get("household")) == HOUSEHOLD]


def totals(packet):
    items = snapshot(packet, "inventory")
    if items is None or any(type(row.get("archived")) is not bool for row in items):
        return "Unknown", "Unknown", "The item list is incomplete at the cutoff."
    if len({identifier(row.get("id")) for row in items}) != len(items):
        raise ValueError("The fixture must contain 1 row per household item.")
    active = [row for row in items if not row["archived"]]
    count = str(len(active))
    if not active:
        return count, "No eligible records", "The household has no active items."

    photos = snapshot(packet, "photos")
    if photos is None or any(not isinstance(row.get("photoRefs"), list) for row in active):
        return count, "Unknown", "The photo list or links are incomplete at the cutoff."
    present = {identifier(row.get("object")) for row in photos}
    covered = sum(bool(present & {identifier(ref) for ref in row["photoRefs"]}) for row in active)
    percent = (Decimal(100 * covered) / len(active)).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
    return count, str(percent), f"{covered} of {count} active items have a linked photo in storage."


def example():
    packet = json.loads(FIXTURE.read_text(encoding="utf-8"))
    count, coverage, photo_check = totals(packet)
    start, cutoff = instant(START), instant(CUTOFF)
    requests = {identifier(row.get("request")) for row in packet["requestLog"]
                if identifier(row.get("household")) == HOUSEHOLD
                and start <= instant(row.get("time")) < cutoff}
    report = packet.get("report", {})
    if (report.get("household") != HOUSEHOLD or not report.get("asOf")
            or instant(report["asOf"]) != cutoff):
        report = {}

    context = dict(scope="Maple Home", audience="Household owner", fictional=True,
                   asOf="July 1, 2026 at 00:00 UTC")
    data = dict(context, title="Inventory check", period="Jun 2026", layout="cards",
                display="numbers", items=[])
    sources = dict(context, period=data["period"], items=[])

    def add(key, name, category, unit, value, rule, source, action, expected=None, **trace):
        base = dict(id=key, version="1", period=data["period"], unit=unit, rule=rule)
        check = "Unverified"
        if expected is not None and value != "Unknown":
            check = "Match" if value == expected else "Difference"
            suffix = "%" if unit == "%" else " " + unit
            source += f" The fictional household report shows {expected}{suffix}."
        data["items"].append(dict(base, name=name, category=category, value=value, source=source,
                                  action=action, check=check, approval="Pending"))
        sources["items"].append(dict(base, **trace))

    add("I1", "Active items", "Inventory", "items", count,
        "Count each saved item in this household once just before the cutoff. Exclude archived items.",
        "The count covers only the fictional inventory.",
        "Check whether the inventory includes each item you still own.",
        expected=report.get("activeItems"), status="Traced",
        evidence="See inventory and report.activeItems in tests/inventory/snapshot.json.",
        records="inventory represents an Azure Cosmos DB for NoSQL container. Its partition key is /household.",
        calculation="Count distinct id values in the household partition where archived is false.",
        read="On the server, verify which household the user belongs to. Read only that household's partition.",
        refresh="At month end, use the full list saved for the cutoff. If the list is incomplete, show Unknown.",
        test="Expect 3 active items. Exclude the archived item and the other household.",
        next="Before you use real records, confirm the container, partition key, and rule for archived items.")
    add("I2", "Photo coverage", "Data quality", "%", coverage,
        "Divide active items with a linked photo in household storage by all active items at the same cutoff. "
        "Multiply by 100. Round to 1 decimal place, with ties rounded up.",
        photo_check + " The check cannot confirm image quality.",
        "Check the photo links for items without a stored photo.",
        expected=report.get("photoCoverage"), status="Traced",
        evidence="See inventory, photos, and report.photoCoverage in tests/inventory/snapshot.json.",
        records="Match inventory.rows.photoRefs to photos.rows.object for the same household. "
                "The photos list shows which files exist in storage.",
        calculation="Count each active item with a matching link once. "
                    "Divide by I1 and multiply by 100. If I1 is 0, show No eligible records.",
        read="Read only the signed-in user's permitted household records and file list. The check needs no image contents.",
        refresh="Use complete lists with the same asOf cutoff. If the file list is missing, show Unknown.",
        test="Expect 2 of 3 items, or 66.7%. A repeated link counts once. A match in another household cannot qualify.",
        next="Confirm that the storage list includes all objects for the household at the cutoff.")
    add("I3", "Export success", "Reliability", "%", "Unknown",
        "Count each household export accepted in June once. "
        "Show the percentage with a completed, readable file before the cutoff.",
        f"The fictional June log lists {len(requests)} distinct export request{'s' if len(requests) != 1 else ''}. "
        "The log cannot confirm acceptance, completion, or readability.",
        "Check for a completed export and a successful file read.",
        status="Partial",
        evidence="See requestLog in tests/inventory/snapshot.json. Job and file records are missing.",
        records="requestLog uses household, request, time, and event. Group retries by household and request.",
        calculation="Divide accepted requests with a readable file by all accepted requests. Multiply by 100. "
                    "The log alone cannot give either count.",
        read="Use only this household's log. Request matching job and file checks through an authorized server.",
        refresh="Include June 1 at midnight UTC. Exclude July 1 at midnight UTC. Recheck when job and file evidence arrives.",
        test="Expect Unknown and Unverified even when the log says success. A second attempt cannot prove the file opens.",
        next="Identify the accepted job record and a successful file read for the same household and request.")
    return data, sources
