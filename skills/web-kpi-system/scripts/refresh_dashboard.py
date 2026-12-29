"""Read approved daily aggregates from SQLite or a JSON export. Never read raw events."""

import argparse
import datetime as dt
import sqlite3
import sys
from pathlib import Path

import build_dashboard as dashboard


def days(end, count):
    last = dt.date.fromisoformat(end)
    if last.isoformat() != end or not 1 <= count <= 12:
        raise dashboard.Invalid("Use YYYY-MM-DD and 1 to 12 days.")
    return [(last - dt.timedelta(days=i)).isoformat() for i in reversed(range(count))]


def read_rows(path, plan, dates):
    if path.suffix.lower() == ".json":
        data = dashboard.read_json(path)
        dashboard.fields(data, ("scope", "audience"), ("fictional", "rows"))
        if (data["fictional"] is not plan["fictional"] or
                any(data[key] != plan[key] for key in ("scope", "audience"))):
            raise dashboard.Invalid("Check the export scope, audience and example status.")
        if not isinstance(data["rows"], list):
            raise dashboard.Invalid("Supply a list of daily results.")
        return data["rows"]

    db = sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)
    try:
        db.row_factory = sqlite3.Row
        db.execute("PRAGMA trusted_schema=OFF")
        return [dict(row) for row in db.execute("""
            SELECT id, version, unit, rule, period, value
              FROM kpi_daily
             WHERE scope COLLATE BINARY=? AND audience COLLATE BINARY=?
               AND fictional=? AND period BETWEEN ? AND ?
        """, (plan["scope"], plan["audience"], plan["fictional"], dates[0], dates[-1]))]
    finally:
        db.close()


def refresh(plan, source, end, count=1):
    """Return dashboard data for an authorized plan and complete UTC days."""
    dashboard.validate(plan)
    dates = days(end, count)
    if dt.date.fromisoformat(end) >= dt.datetime.now(dt.timezone.utc).date():
        raise dashboard.Invalid("Choose a completed UTC day.")
    items = {(i["id"], i["version"]): i for i in plan["items"]}
    if any(i["approval"] == "Pending" for i in items.values()):
        raise dashboard.Invalid("Resolve pending rules before refreshing.")
    values = {}
    for row in read_rows(Path(source), plan, dates):
        dashboard.fields(row, ("id", "version", "unit", "rule", "period", "value"), ())
        key = (row["id"], row["version"])
        if key not in items or row["period"] not in dates:
            continue
        if any(row[k] != items[key][k] for k in ("unit", "rule")):
            raise dashboard.Invalid("A source definition differs from the approved rule.")
        point = (key, row["period"])
        if point in values:
            raise dashboard.Invalid("Duplicate result for a rule and day.")
        if not dashboard.numeric(row["value"]) and row["value"] not in dashboard.STATUSES:
            raise dashboard.Invalid("Invalid daily value.")
        values[point] = row["value"]

    result = dict(plan, items=[], period=dates[0] + " through " + end if count > 1 else end,
                  asOf=end + " end of day UTC (requested cutoff)")
    prior_result = {"note", "entered", "series", "chart", "meaning", "updated", "changeText"}
    for key, item in items.items():
        new = {k: v for k, v in item.items() if k not in prior_result}
        series = [{"period": day, "value": values.get((key, day), "Unknown")} for day in dates]
        available = [p["period"] for p in series if dashboard.numeric(p["value"])]
        coverage = available[-1] if available else "Unknown"
        new.update(series[-1], check="Unverified",
                   source="Daily summary. Latest numeric day in this range (UTC) — " + coverage +
                          ". Check completeness against the original records.")
        if count > 1 and available:
            new.update(series=series, chart=item.get("chart", "bars"))
        else:
            new.pop("comparePrevious", None)
        result["items"].append(new)
    dashboard.validate(result)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("source", type=Path)
    parser.add_argument("end", help="Last complete UTC date, YYYY-MM-DD")
    parser.add_argument("output", type=Path)
    parser.add_argument("--days", type=int, default=1)
    args = parser.parse_args()
    try:
        result = refresh(dashboard.read_json(args.plan), args.source, args.end, args.days)
        page = dashboard.render(result, dashboard.TEMPLATE.read_bytes())
        dashboard.write_outputs([(args.output, page),
                                 (args.output.with_suffix(".md"), dashboard.guide_text(result).encode())])
    except dashboard.Invalid as error:
        sys.exit(str(error))
    except (ValueError, OverflowError, RecursionError, OSError, sqlite3.Error):
        sys.exit("Check the plan, daily source, dates and unused output paths.")


if __name__ == "__main__":
    main()
