"""Draw a private Phase 1 audit and proposed KPI definitions. Requires ReportLab."""

import io
import sys
from pathlib import Path

from build_dashboard import Invalid, read_json, write_outputs

CONTEXT = {"summary": "What we found", "scope": "Who and when", "coverage": "What we examined"}
TRAIL = {"action": "User action", "saved": "Saved record", "reported": "Report result"}
FINDINGS = {"rule": "Current rule", "check": "Our check", "gap": "Still unknown", "next": "Next step"}
MEASURE = {"definition": "What it measures", "action": "How to use it", "status": "What we found"}
DETAILS = {"category": "Category", "scope": "Who and when", "page": "Where to show it", "source": "Where to get data"}
PLAN = {"implementation": "What to change", "test": "How to test it"}
LIMITS = {"project": 100, "title": 100, "version": 24, "appType": 80, "id": 32, "category": 80}
INK, TEAL, MUTED = "#182F3B", "#15594D", "#44596A"
LINE, WASH = "#BBD2CB", "#E9F4EF"
REGULAR, BOLD = "Helvetica", "Helvetica-Bold"
LEFT, RIGHT, BODY = 38, 574, 179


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


def wrap(pdf, text, field, width, font, size):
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


def draw_page(pdf, data, title, groups, number, total, subtitle=""):
    def text(x, y, value, font=BOLD, size=11, color=TEAL):
        pdf.setFont(font, size)
        pdf.setFillColor(color)
        pdf.drawString(x, y, value)

    def line(x1, y1, x2, y2):
        pdf.setStrokeColor(LINE)
        pdf.line(x1, y1, x2, y2)

    text(LEFT, 748, "Phase 1    /    Key performance indicators (KPIs)")
    pdf.drawRightString(RIGHT, 748, "Private   /   Fictional example" if data["fictional"] else "Private")
    line(LEFT, 736, RIGHT, 736)

    y = 723
    project = data["project"]
    if "appType" in data:
        project += "  /  " + data["appType"]
    for key, value, size, color in (("project", project, 13, TEAL), ("title", title, 22, INK)):
        for part in wrap(pdf, value, key, RIGHT - LEFT, BOLD, size):
            y -= size + 4
            text(LEFT, y, part, size=size, color=color)
    if subtitle:
        for part in wrap(pdf, subtitle, "version", RIGHT - LEFT, BOLD, 11):
            y -= 18
            text(LEFT, y, part)
    y -= 15

    rows = {key: wrap(pdf, obj[key], key, RIGHT - BODY - 12, REGULAR, 11)
            for _, obj, group in groups
            for key in group}
    # Reserve the footer, both section headings, and room for the numbered path.
    leading = 14
    heights = {key: max(28 if group is TRAIL else 14, leading * len(rows[key]))
               for _, _, group in groups for key in group}
    padding = (y - 68 - 2 * 39 - sum(heights.values())) / len(rows)
    if padding < 9:
        raise Invalid(f"Shorten the text on sheet {number}. Keep details in the matching register.")

    for caption, _, group in groups:
        if caption:
            text(LEFT, y - 27, caption, size=15, color=INK)
            line(BODY, y - 22, RIGHT, y - 22)
            y -= 39
        for i, (key, label) in enumerate(group.items(), 1):
            height = heights[key] + padding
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
            baseline = center + (len(rows[key]) - 1) * leading / 2 - 4
            for part in rows[key]:
                text(BODY, baseline, part, REGULAR, 11, INK)
                baseline -= leading
            y -= height

    line(LEFT, 52, RIGHT, 52)
    text(LEFT, 34, "Web KPI System    /    Version " + data["version"], REGULAR, 10, MUTED)
    pdf.drawRightString(RIGHT, 34, f"Page {number} of {total}")
    pdf.showPage()


def render(data):
    from reportlab.pdfgen.canvas import Canvas

    current_format = isinstance(data, dict) and ("recommendations" in data or "appType" in data)
    text_fields = ("project", "version", *CONTEXT)
    other_fields = ("fictional", "tasks")
    if current_format:
        text_fields += ("appType",)
        other_fields += ("recommendations",)
    check_fields(data, text_fields, other_fields)
    if not isinstance(data["fictional"], bool):
        raise Invalid("Set fictional to true or false.")
    if not isinstance(data["tasks"], list) or not 1 <= len(data["tasks"]) <= 100:
        raise Invalid("Supply 1 to 100 task sheets.")
    recommendations = data.get("recommendations", [])
    if not isinstance(recommendations, list) or len(recommendations) > 100:
        raise Invalid("Use a list of up to 100 recommendations in priority order.")
    total = len(data["tasks"]) + len(recommendations)
    output = io.BytesIO()
    pdf = Canvas(output, pagesize=(612, 792), invariant=1, pageCompression=1)
    pdf.setTitle("Web KPI System - Phase 1")
    pdf.setAuthor("Web KPI System")
    for number, task in enumerate(data["tasks"], 1):
        check_fields(task, ("title", *TRAIL, *FINDINGS))
        groups = (("", data, CONTEXT), ("What happened", task, TRAIL), ("What we know", task, FINDINGS))
        draw_page(pdf, data, task["title"], groups, number, total)
    identifiers = set()
    for priority, kpi in enumerate(recommendations, 1):
        check_fields(kpi, ("id", "title", "version", *MEASURE, "category", "page", "source", *PLAN))
        pair = (kpi["id"], kpi["version"])
        if pair in identifiers:
            raise Invalid("Use one recommendation per KPI identifier and version.")
        identifiers.add(pair)
        title = kpi["id"] + " · " + kpi["title"]
        subtitle = f"Priority {priority}   /   Rule version {kpi['version']}   /   Pending review in phase 2"
        groups = (("", kpi, MEASURE), ("Where it applies", dict(kpi, scope=data["scope"]), DETAILS),
                  ("Changes to review", kpi, PLAN))
        draw_page(pdf, data, title, groups, len(data["tasks"]) + priority, total, subtitle)
    pdf.save()
    return output.getvalue()


def main(args):
    if len(args) != 2:
        print("Run python build_phase_one.py INPUT.json NEW.pdf")
        return 0 if args in (["-h"], ["--help"]) else 2
    try:
        path = Path(args[1])
        if path.suffix.lower() != ".pdf":
            raise Invalid("Use a file name that ends in .pdf.")
        write_outputs([(path, render(read_json(args[0])))])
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
