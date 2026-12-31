"""Export a detailed KPI review, or reproduce an archived Phase 1 package."""

import io
import ipaddress
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import parse_qsl, quote, urlsplit

from build_dashboard import (ASSESSMENT_HEADING, FEED_LABELS, FEED_LABELS_V2, Invalid,
                             check_dashboard_feed, read_json, write_outputs)

CONTEXT = {"summary": "What we found", "scope": "Who and when", "coverage": "What we examined"}
TRAIL = {"action": "User action", "saved": "Saved record", "reported": "Report result"}
FINDINGS = {"rule": "Current rule", "check": "Our check", "gap": "Still unknown", "next": "Next step"}
MEASURE = {"definition": "What it measures", "action": "How to use it", "status": "What we found"}
DETAILS = {"category": "Category", "scope": "Who and when", "page": "Where to show it", "source": "Where to get data"}
PLAN = {"implementation": "What to change", "test": "How to test it"}
RULE = {"definition": "Counting rule", "action": "Purpose", "category": "Category", "population": "Eligible population",
        "period": "Period", "exclusions": "What to exclude"}
DISPLAY = {"audience": "Who can see it", "page": "Display page", "source": "Data source", "status": "Current tracking"}
CHECK = {"example": "Worked example", "gap": "Measurement gaps", "test": "Acceptance test",
         "implementation": "Proposed change"}
CARD = {"meaning": "Why it matters", "track": "What to track", "example": "Fictional example",
        "filters": "Possible filters", "expansions": "Optional detail", "audience": "Proposed readers",
        "source": "Possible source", "gap": "Known gaps"}
FINAL_RULE = {**RULE, "timezone": "Time zone", "filters": "Selected filters"}
FINAL_DISPLAY = {"audience": "Who can see it", "page": "Display page", "sourceSummary": "Source",
                 "example": "Fictional example", "gap": "Measurement gaps"}
FEED_GROUPS = {"Where the number comes from": ("current", "source", "proposed"),
               "How far back you can look": ("refresh", "history", "backfill"),
               "Keeping the feed running": ("infrastructure", "operations", "verification")}
ASSESSMENT_GROUPS = {"Source and collection": ("source", "current", "collection"),
                     "Changes and dashboard access": ("proposed", "infrastructure", "resultStore", "retrieval"),
                     "Updates and history": ("refresh", "history", "backfill"),
                     "Checks and maintenance": ("verification", "operations")}
DISCOVERY = {
    "journeys": ("User journey", {"actors": "People and records", "goal": "User goal", "start": "Start",
                                 "ready": "Usable outcome", "evidence": "Project evidence"}),
    "research": ("Research source", {"url": "Public source", "checked": "Date checked", "fit": "Why it fits"}),
    "candidates": ("Coverage audit", {"id": "KPI ID", "status": "Coverage status", "priority": "Priority",
                                     "rule": "Current rule", "source": "Fields and access", "coverage": "Coverage and checks",
                                     "gap": "Measurement gaps", "decision": "Reason for choice"}),
    "story": ("What the evidence shows", {"comparison": "Counts and periods", "observation": "Observation",
                                         "interpretation": "Interpretation", "breakdown": "Breakdown",
                                         "decision": "Decision", "limits": "Limits"}),
    "pageMap": ("Page map", {"sourcePage": "Where it starts", "displayPage": "Where results appear",
                            "audience": "Who can see it", "kpis": "KPI IDs", "prompt": "Draft change"}),
    "performance": ("Journey measurement", {"id": "KPI ID", "boundaries": "Start and finish",
                                            "eligibility": "Eligible attempts", "calculation": "Calculation",
                                            "coverage": "Source and coverage", "outcomes": "Attempt outcomes",
                                            "conditions": "Conditions", "response": "Decision and action"}),
}
APP_MONITORING = ("Application alerts and dashboards", {
    "kind": "Record type", "scope": "Application and scope", "rule": "Rule and period",
    "source": "Evidence checked", "audience": "Owner and readers", "response": "Action",
    "coverage": "Coverage and limits",
})
AUDIT_QUESTIONS = {"question": "Business question", "outcome": "Qualifying outcome", "risk": "What could mislead"}
STATUSES = {"Existing", "Different rule", "Can calculate", "Data missing", "Unknown", "Does not apply"}
PRIORITIES = {"Core", "Supporting", "Not recommended"}
EXCLUDED_PER_PAGE = 8
LIMITS = {"project": 100, "title": 100, "version": 24, "appType": 80, "id": 32, "category": 80, "url": 1000}
INK, TEAL, MUTED = "#182F3B", "#15594D", "#44596A"
LINE, WASH = "#BBD2CB", "#E9F4EF"
REGULAR, BOLD = "Helvetica", "Helvetica-Bold"
LEFT, RIGHT, BODY = 38, 574, 179
UPDATE_HINT = "New page? Ask “Update my dashboard.” Open Add KPI, then New suggestions. Select Add to place a widget."
LIVE_HINT = "Optional · Ask AI to show the offline Reviews & SEO sample or help build a live dashboard with your current setup."


def check_fields(obj, names, other=()):
    if not isinstance(obj, dict) or set(obj) != set(names) | set(other):
        raise Invalid("Use the required Phase 1 fields only.")
    for key in names:
        value = obj[key]
        if not isinstance(value, str) or not value.strip() or len(value) > LIMITS.get(key, 300):
            raise Invalid(f"Check the text and length of {key}.")
        try:
            value.encode("cp1252")
        except UnicodeError:
            raise Invalid(f"The PDF font cannot show all characters in {key}.") from None
        if not value.isprintable():
            raise Invalid(f"Use a single paragraph of printable text in {key}.")


def check_label_spacing(value):
    if value != " ".join(value.split()):
        raise Invalid("Remove extra spaces from the KPI ID or version.")


def record_identifier(item, seen, final_format):
    identifier = item["id"]
    if final_format:
        check_label_spacing(identifier)
    key = identifier if final_format else (identifier, item["version"])
    if key in seen:
        raise Invalid("Use a distinct KPI identifier for each recommendation in the report.")
    seen.add(key)


def wrap(pdf, text, field, width, font, size):
    if field == "url":
        # A public documentation URL can be longer than one line. Preserve every character.
        lines = []
        line = ""
        for char in text:
            if pdf.stringWidth(line + char, font, size) > width:
                lines.append(line)
                line = ""
            line += char
        return lines + [line]
    lines = []
    line = ""
    for word in text.strip().split(" "):
        candidate = line + " " + word if line else word
        if pdf.stringWidth(candidate, font, size) <= width:
            line = candidate
        else:
            if pdf.stringWidth(word, font, size) > width:
                raise Invalid(f"A word in {field} is too wide for the page.")
            lines.append(line)
            line = word
    return lines + [line]


def page_layout(pdf, data, title, groups, subtitle):
    project = data["project"]
    if "appType" in data:
        project += "  /  " + data["appType"]
    header = []
    y = 723
    for field, value, size, leading, color in (
        ("project", project, 13, 17, TEAL), ("title", title, 22, 26, INK), ("version", subtitle, 11, 18, TEAL)
    ):
        if value:
            for part in wrap(pdf, value, field, RIGHT - LEFT, BOLD, size):
                y -= leading
                header.append((y, part, size, color))
    top = y - 15
    free = top - 68
    count = 0
    sections = []
    for caption, obj, group in groups:
        heading = wrap(pdf, caption, "heading", RIGHT - LEFT, BOLD, 15) if caption else []
        if heading:
            free -= 39 + 18 * (len(heading) - 1)
        rows = []
        for key, label in group.items():
            lines = wrap(pdf, obj[key], key, RIGHT - BODY - 12, REGULAR, 11)
            height = max(28 if group is TRAIL else 14, 14 * len(lines))
            rows.append((key, label, lines, height))
            free -= height
            count += 1
        sections.append((heading, group, rows))
    return header, top, sections, min(32, free / count)


def draw_page(pdf, data, title, groups, number, total, subtitle="", *, phase_two=False):
    def text(x, y, value, font=BOLD, size=11, color=TEAL):
        pdf.setFont(font, size)
        pdf.setFillColor(color)
        pdf.drawString(x, y, value)

    def line(x1, y1, x2, y2):
        pdf.setStrokeColor(LINE)
        pdf.line(x1, y1, x2, y2)

    phase = "Your choices" if phase_two else "Phase 1"
    text(LEFT, 748, f"{phase}    /    Key performance indicators (KPIs)")
    pdf.drawRightString(RIGHT, 748, "Private   /   Fictional example" if data["fictional"] else "Private")
    line(LEFT, 736, RIGHT, 736)

    header, y, sections, padding = page_layout(pdf, data, title, groups, subtitle)
    if padding < 9:
        raise Invalid(f"Shorten the text on sheet {number}. Keep details in the matching register.")
    for baseline, part, size, color in header:
        text(LEFT, baseline, part, size=size, color=color)
    for heading, group, rows in sections:
        if heading:
            for part in heading[:-1]:
                text(LEFT, y - 27, part, size=15, color=INK)
                y -= 18
            text(LEFT, y - 27, heading[-1], size=15, color=INK)
            rule_start = max(BODY, LEFT + pdf.stringWidth(heading[-1], BOLD, 15) + 10)
            if rule_start < RIGHT:
                line(rule_start, y - 22, RIGHT, y - 22)
            y -= 39
        for i, (key, label, lines, text_height) in enumerate(rows, 1):
            height = text_height + padding
            center = y - height / 2
            if key in ("summary", "next", "definition"):
                pdf.setFillColor(WASH)
                pdf.roundRect(LEFT, y - height, RIGHT - LEFT, height, 6, stroke=0, fill=1)
            if group is TRAIL:
                x = LEFT + 12
                if i > 1:
                    line(x, y, x, center + 11)
                if i < len(TRAIL):
                    line(x, center - 11, x, y - height)
                pdf.setFillColor(TEAL)
                pdf.circle(x, center, 11, stroke=0, fill=1)
                text(x - 3, center - 4, str(i), color="#FFFFFF")
            text(LEFT + (33 if group is TRAIL else 10), center - 4, label)
            baseline = center + (len(lines) - 1) * 14 / 2 - 4
            for part in lines:
                text(BODY, baseline, part, REGULAR, 11, INK)
                baseline -= 14
            y -= height

    line(LEFT, 52, RIGHT, 52)
    footer = "Web KPI System    /    Version " + data["version"]
    if "decisionCards" in data:
        footer += "    /    See decision log" if phase_two else "    /    Owner approval pending"
    if number == 1:
        text(LEFT, 41, UPDATE_HINT, size=10)
        text(LEFT, 29.5, LIVE_HINT, REGULAR, 10, INK)
    baseline = 18 if number == 1 else 34
    text(LEFT, baseline, footer, REGULAR, 10, MUTED)
    pdf.drawRightString(RIGHT, baseline, f"Page {number} of {total}")
    pdf.showPage()


def public_host(host):
    host = host.lower().rstrip(".")
    try:
        address = ipaddress.ip_address(host)
    except ValueError:
        local_suffixes = (".localhost", ".internal", ".local", ".localdomain", ".lan", ".home",
                          ".home.arpa", ".intranet", ".test", ".invalid")
        labels = host.split(".")
        return (len(labels) > 1 and labels[-1][0:1].isalpha() and not host.endswith(local_suffixes)
                and all(label and label.replace("-", "").isalnum() for label in labels))
    return address.is_global and not address.is_multicast


def check_citation(entry):
    message = "Use a public documentation URL without private addresses or credentials."
    try:
        parts = urlsplit(entry["url"])
        # Accessing port also validates its range and format.
        port = parts.port
    except ValueError:
        raise Invalid(message) from None
    if (parts.scheme not in ("http", "https") or not parts.hostname or not public_host(parts.hostname)
            or port == 0 or parts.username is not None or "\\" in entry["url"]
            or any(char.isspace() for char in entry["url"])):
        raise Invalid(message)
    for key, _ in parse_qsl(parts.query, keep_blank_values=True) + parse_qsl(parts.fragment):
        key = key.casefold().replace("-", "_")
        if (key in {"key", "sig", "pwd", "auth", "authorization", "key_pair_id"}
                or any(word in key for word in ("token", "signature", "credential", "password", "secret",
                                                "api_key", "apikey", "access_key", "subscription_key"))):
            raise Invalid(message)
    try:
        checked = date.fromisoformat(entry["checked"])
    except ValueError:
        raise Invalid("Use YYYY-MM-DD for the date checked.") from None
    if checked.isoformat() != entry["checked"]:
        raise Invalid("Use YYYY-MM-DD for the date checked.")


def map_references(ids, selected_versions):
    return ", ".join(f"{key} (rule {selected_versions[key]})" if key in selected_versions else key for key in ids)


def page_map_entry(entry, fields, candidates, selected, selected_versions):
    if isinstance(entry, dict) and "prompt" not in entry:
        fields = {key: label for key, label in fields.items() if key != "prompt"}
    check_fields(entry, ("title", *(key for key in fields if key != "kpis")), ("kpis",))
    ids = entry["kpis"]
    allowed = selected if "prompt" in entry else candidates
    if (not isinstance(ids, list) or not ids or len(ids) > 100
            or any(not isinstance(key, str) or key not in allowed for key in ids)
            or len(set(ids)) != len(ids)):
        raise Invalid("List audited KPI IDs for a page. Use only selected IDs with a draft change.")
    return dict(entry, kpis=map_references(ids, selected_versions)), fields


def grouped_sheets(data, title, groups, metrics, subtitle=""):
    sheets = []
    page = []
    for group in groups:
        if page and metrics is not None and page_layout(metrics, data, title, page + [group], subtitle)[-1] < 9:
            sheets.append((title, page, subtitle))
            page = []
        heading, values, labels = group
        if not page and metrics is not None and len(labels) > 1 and page_layout(metrics, data, title, [group], subtitle)[-1] < 9:
            # An entire section is too tall for an empty page. Repeat its heading above each part.
            part = {}
            for key, label in labels.items():
                trial = (heading, values, {**part, key: label})
                if part and page_layout(metrics, data, title, [trial], subtitle)[-1] < 9:
                    sheets.append((title, [(heading, values, part)], subtitle))
                    part = {}
                part[key] = label
            group = (heading, values, part)
        page.append(group)
    if page:
        sheets.append((title, page, subtitle))
    return sheets


def dashboard_feed_groups(feed):
    groups = ASSESSMENT_GROUPS if "collection" in feed else FEED_GROUPS
    return [(heading, feed, {key: FEED_LABELS_V2[key] for key in keys}) for heading, keys in groups.items()]


def selected_kpi_sheets(data, title, rule, coverage, subtitle, metrics):
    feed = rule["dashboardFeed"]
    details = {"action": "Purpose", "definition": "Counting rule", "period": "Reporting period", "audience": "Who can see it",
               "example": "Fictional example"}
    steps = {"current": "How it works today", "implementation": "Proposed steps",
             "history": "History to keep", "test": "How to test it"}
    step_heading = "How to implement this KPI"
    optional = [(details, "period"), (details, "audience"), (steps, "test"), (steps, "history"),
                (details, "example"), (details, "action")]
    if "collection" in feed:
        step_heading = ASSESSMENT_HEADING
        steps = {"current": "How it works today", "source": "Source to use", "collection": "Collection method",
                 "implementation": "Proposed steps", "refresh": "Refresh schedule",
                 "resultStore": "Result storage", "retrieval": "Dashboard access"}
        optional = [(details, "period"), (steps, "retrieval"), (steps, "resultStore"), (details, "audience"),
                    (steps, "refresh"), (details, "example"), (details, "action"), (steps, "source"), (steps, "collection")]
    overview = [("KPI details", rule, details), (step_heading, {**rule, **feed}, steps)]

    # Move optional rows to continuation pages. Keep the two sections together.
    for fields, key in optional:
        if metrics is None or page_layout(metrics, data, title, overview, subtitle)[-1] >= 9:
            break
        del fields[key]

    shown = details.keys() | steps.keys()
    rule_groups = [
        ("Counting details", rule, {"definition": "Counting rule", "action": "Purpose",
                                    "category": "Category", "population": "Eligible population"}),
        ("Period and filters", rule, {key: FINAL_RULE[key] for key in ("period", "timezone", "exclusions", "filters")}),
        ("Where it applies", rule, FINAL_DISPLAY),
        ("Implementation check", rule, {"test": "How to test it"}),
    ]
    feed_groups = dashboard_feed_groups(feed)
    if "collection" in feed:
        feed_groups.insert(0, ("Evidence and calculation", dict(rule, coverage=coverage),
                               {"coverage": "Existing coverage", "status": "Current tracking",
                                "calculation": "How to calculate"}))
    remaining = feed_groups + rule_groups if "collection" in feed else rule_groups + feed_groups
    groups = []
    for heading, values, labels in remaining:
        fields = {key: label for key, label in labels.items() if key not in shown}
        if fields:
            groups.append((heading, values, fields))
    continuation = grouped_sheets(data, f"Dashboard feed · {title}", groups, metrics, subtitle)
    return [(title, overview, subtitle), *continuation]


def discovery_sections(data):
    if data.get("reportFormat") == "dashboard-feed-v3":
        return {"appMonitoring": APP_MONITORING, **DISCOVERY}
    return DISCOVERY


def unselected_status(data, entry):
    if "starterSet" in data and entry["priority"] != "Not recommended":
        return "Outside selected set"
    return "Not offered"


def discovery_sheets(data, choices, metrics):
    discovery = data["discovery"]
    with_cards = "decisionCards" in data
    has_limit = with_cards and isinstance(discovery, dict) and "researchLimit" in discovery
    sections = discovery_sections(data)
    check_fields(discovery, ("researchLimit",) if has_limit else (), sections)
    if with_cards and (not discovery["journeys"] or not discovery["story"]):
        raise Invalid("Describe at least one user journey and one business story. Record unknowns and limits.")
    if with_cards and not discovery["research"] and not has_limit:
        raise Invalid("Give the researchLimit when public research is unavailable.")
    sheets = []
    if has_limit:
        sheets.append(("Research limits", (("", discovery, {"researchLimit": "What limited research"}),), ""))
    candidates = {}
    offered = {}
    performance = set()
    mapped = set()
    selected = {entry["id"]: entry["title"] for entry in data["recommendations"]}
    selected_versions = {entry["id"]: entry["version"] for entry in data["recommendations"]} if with_cards else {}
    # Research comes before the audit on paper. Its links can be checked after the audit.
    research_ids = []
    for section, (label, fields) in sections.items():
        entries = discovery[section]
        if section == "appMonitoring":
            if not isinstance(entries, list) or not entries:
                raise Invalid("List the application alerts and dashboards. Include a source check when coverage is unknown.")
        elif not isinstance(entries, list) or len(entries) > 100:
            raise Invalid(f"Use up to 100 entries for {section}.")
        groups = []
        for entry in entries:
            labels = fields
            if with_cards and section == "candidates":
                labels = {**labels, **AUDIT_QUESTIONS}
            if section == "pageMap":
                mapped_entry, labels = page_map_entry(entry, fields, candidates, selected, selected_versions)
                mapped.update(entry["kpis"])
                entry = mapped_entry
            elif section == "research" and with_cards:
                labels = dict(labels, definition="Source definition", kpis="Related KPI IDs")
                check_fields(entry, ("title", *(key for key in labels if key != "kpis")), ("kpis",))
                ids = entry["kpis"]
                if (not isinstance(ids, list) or not 1 <= len(ids) <= 100
                        or any(not isinstance(key, str) for key in ids) or len(set(ids)) != len(ids)):
                    raise Invalid("Link each research source to distinct audited KPI IDs.")
                research_ids.extend(ids)
                entry = dict(entry, kpis=", ".join(ids))
            elif section == "candidates" and isinstance(entry, dict) and "offered" in entry:
                check_fields(entry, ("title", *labels), ("offered",))
                if not isinstance(entry["offered"], bool):
                    raise Invalid("Set offered to true or false.")
            else:
                check_fields(entry, ("title", *labels))
            if section == "appMonitoring" and entry["kind"] not in ("Alert", "Dashboard", "Source check"):
                raise Invalid("Use Alert, Dashboard, or Source check for an application monitoring record.")
            if section == "research":
                check_citation(entry)
            elif section == "candidates":
                check_label_spacing(entry["id"])
                if entry["id"] in candidates or entry["status"] not in STATUSES or entry["priority"] not in PRIORITIES:
                    raise Invalid("Check the candidate IDs, coverage statuses, and priorities.")
                candidates[entry["id"]] = entry["title"]
                if entry.get("offered", entry["priority"] != "Not recommended"):
                    if entry["status"] == "Does not apply" or entry["priority"] == "Not recommended":
                        raise Invalid("Explain a screened-out candidate and leave it outside the offered set.")
                    offered[entry["id"]] = entry["title"]
                    result = "Selected" if entry["id"] in selected else "Owner declined"
                else:
                    result = unselected_status(data, entry)
                entry = dict(entry, review=result)
                labels = dict(labels, review="Review status")
                if with_cards:
                    # Field names, access paths and collection checks belong in the register.
                    labels = {key: value for key, value in labels.items() if key not in ("source", "coverage")}
            elif section == "performance":
                if entry["id"] in performance or selected.get(entry["id"]) != entry["title"]:
                    raise Invalid("Match each performance definition to one selected KPI ID and title.")
                performance.add(entry["id"])
                if with_cards:
                    labels = {key: labels[key] for key in ("id", "boundaries", "outcomes", "conditions", "response")}
            groups.append((entry["title"], entry, labels))
        sheets.extend(grouped_sheets(data, label, groups, metrics))
    if offered != choices:
        raise Invalid("Match each offered KPI ID and title to one selected or excluded recommendation.")
    if any(key not in candidates for key in research_ids):
        raise Invalid("Link each research source to audited KPI IDs.")
    if not selected.keys() <= mapped:
        raise Invalid("Include a page map entry for every selected KPI.")
    return sheets


def decision_sheets(data, choices, metrics):
    cards = data["decisionCards"]
    if not isinstance(cards, list) or len(cards) != len(choices):
        raise Invalid("Supply one decision card per offered recommendation.")
    audits = {entry["id"]: entry for entry in data["discovery"]["candidates"]}
    selected = {entry["id"]: entry for entry in data["recommendations"]}
    declined = {entry["id"]: entry for entry in data["excluded"]}
    seen = set()
    decision_ids = set()
    sheets = []
    definitions = {}
    exclusions = []
    for card in cards:
        check_fields(card, ("decisionId", "id", "version", *CARD))
        decision_id, key, version = card["decisionId"], card["id"], card["version"]
        if not re.fullmatch(r"dc(?:0[1-9]|[1-9][0-9]+)", decision_id) or decision_id in decision_ids:
            raise Invalid("Use distinct decision IDs in the form dc01, dc02, ... dc100.")
        if key not in choices or key in seen:
            raise Invalid("Match each decision card to one distinct offered KPI.")
        check_label_spacing(version)
        seen.add(key)
        decision_ids.add(decision_id)
        audit = audits[key]
        result = "Selected" if key in selected else "Owner declined"
        title = f"{decision_id} · {choices[key]}"
        subtitle = f"KPI {key}   /   Rule version {version}   /   {result}"
        details = dict(card, coverage=audit["status"])
        groups = (("Recommendation", details, {"coverage": "Existing coverage", **CARD}),)
        sheets.append((title, groups, subtitle))
        if key in selected:
            definition = selected[key]
            settled = definition["version"]
            subtitle = f"{decision_id}   /   Rule version {settled}"
            if settled != version:
                if definition.get("revisedFrom") != version or "notes" not in definition:
                    raise Invalid("Link the revised rule to its offered version and record the owner's change in notes.")
                subtitle += f"   /   Offered as {version}"
            elif "revisedFrom" in definition:
                raise Invalid("Use revisedFrom only when the selected and offered rule versions differ.")
            category = definitions.setdefault(definition["category"], [])
            kpi_title = f"{key} · {choices[key]}"
            if "dashboardFeed" in definition:
                category.extend(selected_kpi_sheets(data, kpi_title, definition, audit["status"], subtitle, metrics))
            else:
                groups = (("Selected definition", definition, FINAL_RULE),
                          ("Where it applies", definition, FINAL_DISPLAY))
                category.append((kpi_title, groups, subtitle))
        else:
            exclusions.append((title, {"rule": f"{key} · Rule version {version}", "reason": declined[key]["reason"]},
                               {"rule": "KPI and rule", "reason": "Owner chose No"}))
    for category_sheets in definitions.values():
        sheets.extend(category_sheets)
    sheets.extend(grouped_sheets(data, "Excluded recommendations", exclusions, metrics))
    return sheets


def report_sheets(data, metrics=None, *, phase_two=False):
    """Validate the input and return the ordered content without creating a document."""

    with_cards = isinstance(data, dict) and "decisionCards" in data
    if phase_two and not with_cards:
        raise Invalid("A Phase 2 export needs the reviewed decision cards.")
    final_format = isinstance(data, dict) and "excluded" in data
    has_recommendations = isinstance(data, dict) and ("recommendations" in data or "appType" in data or final_format)
    text_fields = ("project", "version", *CONTEXT)
    other_fields = ("fictional", "tasks")
    with_feed = isinstance(data, dict) and "reportFormat" in data
    if with_feed:
        if data["reportFormat"] not in ("dashboard-feed-v1", "dashboard-feed-v2", "dashboard-feed-v3") or not with_cards:
            raise Invalid("Use a supported dashboard feed format with a complete decision-card report.")
        text_fields += ("reportFormat",)
    if has_recommendations:
        text_fields += ("appType",)
        other_fields += ("recommendations",)
    if final_format:
        other_fields += ("excluded",)
        if "discovery" in data:
            other_fields += ("discovery",)
    if with_cards:
        if not final_format or "discovery" not in data:
            raise Invalid("Include the discovery, selected and excluded records with decision cards.")
        other_fields += ("decisionCards",)
        if "starterSet" in data:
            if data["starterSet"] not in ("Essential", "Recommended", "Custom"):
                raise Invalid("Choose Essential, Recommended or Custom for the starter set.")
            text_fields += ("starterSet",)
    check_fields(data, text_fields, other_fields)
    if final_format:
        check_label_spacing(data["version"])
    if not isinstance(data["fictional"], bool):
        raise Invalid("Set fictional to true or false.")
    if not isinstance(data["tasks"], list) or not 1 <= len(data["tasks"]) <= 100:
        raise Invalid("Supply 1 to 100 task sheets.")
    recommendations = data.get("recommendations", [])
    excluded = data.get("excluded", [])
    if not isinstance(recommendations, list) or not isinstance(excluded, list):
        raise Invalid("Supply a list for each set of recommendations.")
    if len(recommendations) + len(excluded) > 100:
        raise Invalid("Supply up to 100 recommendations in total.")
    sheets = []
    for task in data["tasks"]:
        check_fields(task, ("title", *TRAIL, *FINDINGS))
        groups = (("", data, CONTEXT), ("What happened", task, TRAIL), ("What we know", task, FINDINGS))
        choices = ""
        if final_format:
            label = "Reviewed definitions" if phase_two else "Selected for definition"
            choices = f"{label}: {len(recommendations)}    /    Excluded: {len(excluded)}"
            if "starterSet" in data:
                choices = data["starterSet"] + "    /    " + choices
        sheets.append((task["title"], groups, choices))
    identifiers = set()
    for priority, kpi in enumerate(recommendations, 1):
        if final_format:
            fields = ("id", "title", "version", *RULE, *DISPLAY, *CHECK)
            if with_cards:
                fields += ("timezone", "filters", "sourceSummary", "calculation")
                if isinstance(kpi, dict):
                    fields += tuple(key for key in ("notes", "revisedFrom") if key in kpi)
            if with_feed and (not isinstance(kpi, dict) or "dashboardFeed" not in kpi):
                raise Invalid("Include dashboardFeed for every selected KPI in this report format.")
            check_fields(kpi, fields, ("dashboardFeed",) if with_feed else ())
            if with_feed:
                labels = FEED_LABELS if data["reportFormat"] == "dashboard-feed-v1" else FEED_LABELS_V2
                check_dashboard_feed(kpi["dashboardFeed"], labels)
            check_label_spacing(kpi["version"])
            subtitle = f"Selected for definition   /   Rule version {kpi['version']}"
            groups = (("", kpi, RULE), ("Where it applies", kpi, DISPLAY), ("How to check it", kpi, CHECK))
        else:
            check_fields(kpi, ("id", "title", "version", *MEASURE, "category", "page", "source", *PLAN))
            subtitle = f"Priority {priority}   /   Rule version {kpi['version']}   /   Earlier proposal"
            groups = (("", kpi, MEASURE), ("Where it applies", dict(kpi, scope=data["scope"]), DETAILS),
                      ("Changes to review", kpi, PLAN))
        record_identifier(kpi, identifiers, final_format)
        title = kpi["id"] + " · " + kpi["title"]
        if not with_cards:
            sheets.append((title, groups, subtitle))
    for start in range(0, len(excluded), EXCLUDED_PER_PAGE):
        values = {}
        for number, item in enumerate(excluded[start:start + EXCLUDED_PER_PAGE], start + 1):
            fields = ("id", "title", "reason") if with_cards or isinstance(item, dict) and "reason" in item else ("id", "title")
            check_fields(item, fields)
            record_identifier(item, identifiers, final_format=True)
            note = " - " + item["reason"] if "reason" in item else ""
            values[f"excluded row {number}"] = f"{item['id']} · {item['title']}{note}"
        groups = (("", values, dict.fromkeys(values, "Owner chose No")),)
        if not with_cards:
            sheets.append(("Excluded recommendations", groups, ""))
    if "discovery" in data:
        choices = {entry["id"]: entry["title"] for entry in recommendations + excluded}
        discovery = discovery_sheets(data, choices, metrics)
        if with_cards:
            sheets.extend(decision_sheets(data, choices, metrics))
        if data.get("reportFormat") in ("dashboard-feed-v2", "dashboard-feed-v3") and len(recommendations) > 1:
            source_map = [(f"{kpi['id']} · {kpi['title']} · Rule {kpi['version']}", kpi["dashboardFeed"],
                           {"source": "Source to use", "collection": "Collection method"})
                          for kpi in recommendations]
            sheets[:0] = grouped_sheets(data, "Dashboard data sources", source_map, metrics,
                                        "Collection plan   /   See each KPI for current coverage")
        sheets.extend(discovery)
    return sheets


def render(data, *, phase_two=False):
    from reportlab.pdfgen.canvas import Canvas

    output = io.BytesIO()
    pdf = Canvas(output, pagesize=(612, 792), invariant=1, pageCompression=1)
    sheets = report_sheets(data, metrics=pdf, phase_two=phase_two)
    pdf.setTitle("Web KPI System - Your choices" if phase_two else "Web KPI System - Phase 1")
    pdf.setAuthor("Web KPI System")
    for number, (title, groups, subtitle) in enumerate(sheets, 1):
        draw_page(pdf, data, title, groups, number, len(sheets), subtitle, phase_two=phase_two)
    pdf.save()
    return output.getvalue()


def markdown_text(value):
    """Keep private input literal, including Markdown, HTML and automatic links."""
    if not re.search(r"[\\\x60*_\[\]<>|~!#@&:]|www\.", value, re.IGNORECASE):
        return value
    longest = max((len(run) for run in re.findall(r"\x60+", value)), default=0)
    fence = chr(96) * (longest + 1)
    return f"{fence} {value} {fence}"


def render_register(data, register_name="KPI-REGISTER.md", *, phase_two=False):
    """Return the private register for the same validated input as the current PDF."""
    report_sheets(data, phase_two=phase_two)
    if "decisionCards" not in data:
        raise Invalid("Use the current decision-card input to generate a matching register.")
    version = markdown_text(data["version"])
    approval = "See the decision log for approvals" if phase_two else "Owner approval pending"
    title = "Your tracking list" if phase_two else "Suggested numbers to track"
    parts = [f"# {markdown_text(data['project'])} · {title}",
             f"Private · Report version {version} · {approval}"]
    if data["fictional"]:
        parts.append("This example uses fictional records.")
    parts.append("Start with **What we found**. Read the **Decision cards** to compare your choices. "
                 "Use **Selected definitions** to check how each number is counted.")

    if "starterSet" in data:
        parts.append("Starter set · " + data["starterSet"])

    def rows(entry, fields):
        lines = []
        for key, label in fields.items():
            if key not in entry:
                continue
            value = entry[key]
            if key == "url":
                # Only URLs checked as public citations can become active links.
                value = "<" + quote(value, safe=":/?#[]@!$&'()*+,;=%") + ">"
            else:
                if isinstance(value, list):
                    value = ", ".join(value)
                value = markdown_text(value)
            lines.append(f"- **{label}** · {value}")
        parts.append("\n".join(lines))

    def heading(label, count):
        parts.append(f"## {label} ({count})")

    def entry_title(value):
        parts.append("### " + markdown_text(value))

    rows(data, {"appType": "Application type", **CONTEXT})
    parts.append("**Continual KPI monitoring** · Ask your assistant to check for useful numbers each time "
                 "you work together on a page. You can also say **Update my dashboard**. "
                 "Open the dashboard page you want. Under **Add KPI → New suggestions**, "
                 "select **Add** to place a widget. Your other widgets stay in place.")
    parts.append("**Optional live dashboard** · Ask “Help me build a live dashboard using my current setup.” "
                 "The AI assistant reviews the setup you allow it to see and suggests a private plan. "
                 "You choose what to connect. Ask **Check my dashboard** to compare the refreshed numbers "
                 "with your records.")
    heading("Task checks", len(data["tasks"]))
    for task in data["tasks"]:
        entry_title(task["title"])
        rows(task, {**TRAIL, **FINDINGS})

    discovery = data["discovery"]
    if "researchLimit" in discovery:
        rows(discovery, {"researchLimit": "Research limits"})
    audits = {entry["id"]: entry for entry in discovery["candidates"]}
    cards = {entry["id"]: entry for entry in data["decisionCards"]}
    selected = {entry["id"]: entry for entry in data["recommendations"]}
    declined = {entry["id"]: entry for entry in data["excluded"]}

    for section, (label, fields) in discovery_sections(data).items():
        entries = discovery[section]
        heading(label, len(entries))
        for entry in entries:
            entry_title(entry["title"])
            labels = fields
            if section == "research":
                labels = dict(labels, definition="Source definition", kpis="Related KPI IDs")
            if section == "pageMap":
                versions = {key: rule["version"] for key, rule in selected.items()}
                entry = dict(entry, kpis=map_references(entry["kpis"], versions))
            if section == "candidates":
                key = entry["id"]
                disposition = unselected_status(data, entry)
                if key in cards:
                    disposition = "Selected" if key in selected else "Owner declined"
                entry = dict(entry, result=disposition)
                labels = {**labels, **AUDIT_QUESTIONS, "result": "Review status"}
                if key in cards:
                    entry.update(decisionId=cards[key]["decisionId"], version=cards[key]["version"])
                    labels = dict(labels, decisionId="Decision ID", version="Rule version")
            rows(entry, labels)

    heading("Decision cards", len(cards))
    selected_choice = f"Selected with {data['starterSet']}" if "starterSet" in data else "Yes"
    for key, card in cards.items():
        entry_title(f"{card['decisionId']} · {audits[key]['title']}")
        rows(dict(card, coverage=audits[key]["status"], result=selected_choice if key in selected else "No"),
             {"id": "KPI ID", "version": "Rule version", "coverage": "Existing coverage", **CARD, "result": "Owner choice"})

    heading("Selected definitions", len(selected))
    categories = {}
    for entry in selected.values():
        categories.setdefault(entry["category"], []).append(entry)
    for category, entries in categories.items():
        entry_title(category)
        for entry in entries:
            card = cards[entry["id"]]
            parts.append("#### " + markdown_text(f"{card['decisionId']} · {entry['id']} · {entry['title']}"))
            fields = {"version": "Rule version", "revisedFrom": "Originally offered rule version",
                      **FINAL_RULE, **FINAL_DISPLAY, "calculation": "Detailed calculation",
                      "source": "Source fields and access", "status": "Current tracking", "notes": "Confirmed notes",
                      "test": "Acceptance test"}
            assessed = "collection" in entry.get("dashboardFeed", {})
            if assessed:
                for key in ("source", "status", "calculation", "test"):
                    del fields[key]
            rows(entry, fields)
            feed_instruction = ""
            if "dashboardFeed" in entry:
                feed_heading = ASSESSMENT_HEADING if assessed else "Dashboard feed"
                parts.append(f"##### {feed_heading}")
                if assessed:
                    rows(dict(entry, coverage=audits[entry["id"]]["status"]),
                         {"coverage": "Existing coverage", "status": "Current tracking", "source": "Source fields and access",
                          "calculation": "Detailed calculation", "implementation": "Proposed steps", "test": "Acceptance test"})
                for label, feed, fields in dashboard_feed_groups(entry["dashboardFeed"]):
                    parts.append(f"**{label}**")
                    rows(feed, fields)
                feed_instruction = (f" Use the {feed_heading} section of this entry for the source, refresh schedule, "
                                    "history, and checks. Confirm coverage before reporting values for earlier dates.")
            parts.append("**Draft implementation prompt**")
            reference = markdown_text(f"{card['decisionId']} · {entry['id']} · {entry['title']} · Rule version {entry['version']}")
            instructions = (
                "Use the decision log for the approved rule and plan. "
                "Confirm that the owner authorized these local edits."
                if phase_two else
                "Attach the Phase 1 approval recorded in STATUS.md or its project equivalent. "
                "Attach the Phase 2 decision that permits this local change for this rule and scope."
            )
            parts.append(
                f"> Attach {markdown_text(register_name)} for {markdown_text(data['project'])}, report version {version}. "
                f"Use {reference}. {instructions} "
                "If an attachment or permission is missing, ask for it before editing.\n>\n"
                f"> Use the selected calculation, source, time zone, and exclusions in that entry. "
                f"Population: {markdown_text(entry['population'])} Audience: {markdown_text(entry['audience'])} "
                f"Display: {markdown_text(entry['page'])}\n>\n"
                f"> Change: {markdown_text(entry['implementation'])} Test: {markdown_text(entry['test'])}{feed_instruction}")

    heading("Excluded recommendations", len(declined))
    for key, entry in declined.items():
        card = cards[key]
        entry_title(f"{card['decisionId']} · {key} · {entry['title']}")
        rows(dict(entry, version=card["version"]), {"version": "Rule version", "reason": "Owner chose No"})
    next_step = ("Plan a dashboard check for each chosen measure. Use the reviewed plan for authorized work." if phase_two else
                 f"Phase 1 stays open. Ask the owner to approve the PDF and register for report version {version}.")
    parts.append(f"{next_step} Get separate permission for app changes, commits, pushes, or deployment.")
    return ("\n\n".join(parts) + "\n").encode("utf-8")


def main(args):
    phase_two = args[:1] == ["--phase-2"]
    if phase_two:
        args = args[1:]
    if len(args) not in (2, 3) or (phase_two and len(args) != 3):
        print("Run python build_phase_one.py --phase-2 INPUT.json NEW.pdf NEW.md for a completed review. "
              "For an archived report, omit --phase-2 and use its original output format.")
        return 0 if args in (["-h"], ["--help"]) else 2
    try:
        path = Path(args[1])
        if path.suffix.lower() != ".pdf":
            raise Invalid("Use a file name that ends in .pdf.")
        data = read_json(args[0])
        if "decisionCards" in data and len(args) != 3:
            raise Invalid("Give a new .md register path with the current Phase 1 PDF path.")
        outputs = []
        if len(args) == 3:
            register = Path(args[2])
            if register.suffix.lower() != ".md":
                raise Invalid("Use a file name that ends in .md for the register.")
            if not register.name.isprintable():
                raise Invalid("Use a printable register file name.")
            outputs.append((register, render_register(data, register.name, phase_two=phase_two)))
        outputs.append((path, render(data, phase_two=phase_two)))
        write_outputs(outputs)
    except Invalid as error:
        print(error, file=sys.stderr)
    except FileExistsError:
        print("The output file exists. Select a new file name.", file=sys.stderr)
    except ImportError:
        print("Use a Python environment with ReportLab to create the PDF.", file=sys.stderr)
    except (ValueError, RecursionError):
        print("Check the JSON format and UTF-8 encoding.", file=sys.stderr)
    except OSError:
        print("Check the input and output paths and permissions.", file=sys.stderr)
    else:
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
