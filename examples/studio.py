"""Fictional booking service. Run with a new private output directory."""

import json
from pathlib import Path
import sqlite3
import sys

SCRIPTS = Path(__file__).resolve().parents[1] / "skills" / "web-kpi-system" / "scripts"
sys.path.insert(0, str(SCRIPTS))
import build_dashboard as dashboard
from refresh_dashboard import refresh

RULES = [
    ("B1", "Confirmed bookings", "bookings", "Count first confirmations.",
     "Check class capacity.", "confirmation", "operation"),
    ("L1", "Successful sign-ins", "sign-ins", "Count interactive successes once per operation.",
     "Check whether members can sign in.", "login", "operation"),
    ("L2", "Accounts signing in", "accounts", "Count distinct accounts with an interactive success.",
     "Compare reach with sign-in volume.", "login", "account"),
]
DAYS = ["2025-06-01", "2025-06-02", "2025-06-03"]
EVENTS = [
    # Scope, confirmed UTC date, event, stable operation key, fictional account
    ("Studio A", DAYS[0], "confirmation", "b1", "a"),
    ("Studio A", DAYS[1], "login", "s0", "a"),
    ("Studio A", DAYS[2], "login", "s1", "a"),
    ("Studio A", DAYS[2], "login", "s2", "a"),
    ("Studio A", DAYS[2], "login", "s2", "a"),  # retry
    ("Studio A", DAYS[2], "renewal", "r1", "a"),
    ("Studio A", DAYS[2], "failure", "f1", "b"),
    ("Studio A", DAYS[2], "confirmation", "b2", "a"),
    ("Studio A", DAYS[2], "confirmation", "b2", "a"),  # second client
    ("Studio B", DAYS[2], "confirmation", "b2", "c"),
]


def plan():
    items = [dict(id=key, version="1", name=name, unit=unit, rule=rule, action=action,
                  category="Bookings" if event == "confirmation" else "Members",
                  source="Fictional studio log", period="Pending", value="Unknown",
                  approval="Approved", check="Unverified")
             for key, name, unit, rule, action, event, column in RULES]
    return dict(title="Studio bookings", scope="Studio A", audience="Owner", fictional=True,
                period="Pending", asOf="Pending", layout="cards", display="both", items=items)


def initialize(db):
    db.executescript("""
        CREATE TABLE activity(scope TEXT, day TEXT, event TEXT, operation TEXT, account TEXT);
        CREATE TABLE kpi_daily(
            scope TEXT, audience TEXT, fictional INTEGER, id TEXT, version TEXT,
            unit TEXT, rule TEXT, period TEXT, value TEXT,
            PRIMARY KEY(scope, audience, fictional, id, version, period)
        );
    """)
    db.executemany("INSERT INTO activity VALUES(?,?,?,?,?)", EVENTS)


def summarize(db, scope, complete_days):
    # Only the fictional fixture guarantees these days are complete.
    with db:
        for day in complete_days:
            for key, name, unit, rule, action, event, column in RULES:
                # The column comes exclusively from RULES above.
                value, = db.execute(f"""
                    SELECT COUNT(DISTINCT {column}) FROM activity
                    WHERE scope=? AND day=? AND event=?
                """, (scope, day, event)).fetchone()
                db.execute("""
                    INSERT INTO kpi_daily VALUES(?, 'Owner', 1, ?, '1', ?, ?, ?, ?)
                    ON CONFLICT(scope, audience, fictional, id, version, period)
                    DO UPDATE SET value=excluded.value
                """, (scope, key, unit, rule, day, str(value)))


def main(folder):
    folder.mkdir(mode=0o700)
    path = folder / "daily.sqlite"
    db = sqlite3.connect(path)
    try:
        initialize(db)
        summarize(db, "Studio A", DAYS)
    finally:
        db.close()
    data = refresh(plan(), path, DAYS[-1], 3)
    actual = [[p["value"] for p in item["series"]] for item in data["items"]]
    if actual != [["1", "0", "1"], ["0", "1", "2"], ["0", "1", "1"]]:
        raise SystemExit("Unexpected totals. Check the fixture before delivery.")
    dashboard.write_outputs([
        (folder / "plan.json", json.dumps(plan(), indent=2).encode()),
        (folder / "studio.html", dashboard.render(data, dashboard.TEMPLATE.read_bytes())),
        (folder / "studio.md", dashboard.guide_text(data).encode()),
    ])
    print("Fictional daily counts passed. Open", folder / "studio.html")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
