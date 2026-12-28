"""Serve the fictional Cedar Classes weekly report on localhost."""

import argparse
from base64 import b64encode
from contextlib import closing
from dataclasses import dataclass
from datetime import date, datetime, time, timedelta, timezone
from hmac import compare_digest
from html import escape
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from pathlib import Path
import secrets
import sqlite3
from typing import Optional


FIXTURE = Path(__file__).resolve().parents[1] / "tests" / "booking-evidence.json"
CEDAR_OWNER = "cedar"
FIXTURE_START = date(2026, 6, 1)
FIXTURE_CLOCK = datetime(2026, 6, 9, tzinfo=timezone.utc)
FOLLOW_UP = timedelta(hours=24)

# Resolve first confirmations and first starts before filtering the week.
BOOKINGS = """
    WITH first_confirmation AS (
        SELECT booking_key, MIN(confirmed_at) AS first_at
        FROM confirmation
        WHERE owner = :owner
        GROUP BY booking_key
    )
    SELECT COUNT(*) FROM first_confirmation WHERE first_at >= :start AND first_at < :end
"""

ATTEMPTS = """
    WITH first_start AS (
        SELECT attempt_key, MIN(started_at) AS first_at
        FROM booking_start
        WHERE owner = :owner
        GROUP BY attempt_key
    )
    SELECT COUNT(*), COUNT(CASE WHEN EXISTS (
        SELECT 1 FROM confirmation AS c
        WHERE c.owner = :owner AND c.attempt_key = first_start.attempt_key
            AND c.confirmed_at BETWEEN first_start.first_at AND first_start.first_at + :follow_up
    ) THEN 1 END)
    FROM first_start
    WHERE first_at >= :start AND first_at < :end
"""


@dataclass(frozen=True)
class Coverage:
    covered_from: int
    complete_before: int
    expected_by: Optional[int]


@dataclass(frozen=True)
class Reading:
    value: str
    freshness: str


@dataclass(frozen=True)
class WeekSummary:
    period: str
    bookings: Reading
    completion: Reading


def utc_midnight(day):
    return datetime.combine(day, time.min, timezone.utc)


def utc_label(timestamp):
    instant = datetime.fromtimestamp(timestamp, timezone.utc)
    precision = "seconds" if instant.second else "minutes"
    return instant.isoformat(sep=" ", timespec=precision).removesuffix("+00:00") + " UTC"


def initialize(db):
    db.executescript("""
        CREATE TABLE confirmation (
            owner TEXT NOT NULL, booking_key TEXT NOT NULL,
            confirmed_at INTEGER NOT NULL, attempt_key TEXT
        );
        CREATE TABLE booking_start (
            owner TEXT NOT NULL, attempt_key TEXT NOT NULL, started_at INTEGER NOT NULL
        );
        CREATE TABLE source_coverage (
            owner TEXT NOT NULL, source TEXT NOT NULL, covered_from INTEGER NOT NULL,
            complete_before INTEGER NOT NULL, expected_by INTEGER,
            PRIMARY KEY (owner, source),
            CHECK (covered_from <= complete_before)
        );
    """)


def seed_cedar(db):
    evidence = json.loads(FIXTURE.read_text(encoding="utf-8"))
    if evidence.get("fictional") is not True:
        raise ValueError("Use the fictional Cedar Classes fixture.")
    start = utc_midnight(FIXTURE_START)
    end = start + timedelta(days=7)
    confirmations = [
        (CEDAR_OWNER, row["bookingKey"],
         int(datetime.fromisoformat(row["confirmedAt"].replace("Z", "+00:00")).timestamp()))
        for row in evidence["E2"]
    ]
    with db:
        db.executemany("INSERT INTO confirmation VALUES (?, ?, ?, NULL)", confirmations)
        db.execute("INSERT INTO source_coverage VALUES (?, 'confirmations', ?, ?, NULL)",
                   (CEDAR_OWNER, int(start.timestamp()), int(end.timestamp())))


def coverage_gap(source, label, start, end, as_of):
    if source is None:
        return Reading("Unknown", f"{label} are unavailable.")
    if source.covered_from <= start and source.complete_before >= end:
        return None
    overdue = source.expected_by is not None and as_of >= source.expected_by
    return Reading("Late data" if overdue else "Unknown",
                   f"{label} lack full coverage. Source cutoff {utc_label(source.complete_before)}.")


def read_week(db, owner, as_of):
    """Read one verified owner's most recent closed week from the source records."""
    if as_of.utcoffset() is None:
        raise ValueError("Use a time with a UTC offset.")
    today = as_of.astimezone(timezone.utc).date()
    end = today - timedelta(days=today.weekday())
    start = end - timedelta(days=7)
    start_at = int(utc_midnight(start).timestamp())
    end_at = int(utc_midnight(end).timestamp())
    follow_up = int(FOLLOW_UP.total_seconds())
    ready_at = end_at + follow_up
    now = int(as_of.timestamp())
    period = f"{start.isoformat()} to {(end - timedelta(days=1)).isoformat()} (UTC)"
    sources = {
        source: Coverage(covered_from, complete_before, expected_by)
        for source, covered_from, complete_before, expected_by in db.execute(
            "SELECT source, covered_from, complete_before, expected_by FROM source_coverage WHERE owner=?",
            (owner,),
        )
    }
    confirmations = sources.get("confirmations")
    params = dict(owner=owner, start=start_at, end=end_at, follow_up=follow_up)

    bookings = coverage_gap(confirmations, "Confirmation records", start_at, end_at, now)
    if bookings is None:
        count, = db.execute(BOOKINGS, params).fetchone()
        unit = "booking" if count == 1 else "bookings"
        bookings = Reading(f"{count} {unit}", f"Confirmation source cutoff {utc_label(confirmations.complete_before)}.")

    if now < ready_at:
        completion = Reading("Unknown", f"The 24-hour follow-up ends at {utc_label(ready_at)}.")
    else:
        completion = coverage_gap(sources.get("starts"), "Booking-start records", start_at, end_at, now)
        if completion is None:
            completion = coverage_gap(confirmations, "Confirmation outcomes", start_at, ready_at, now)
        if completion is None:
            total, complete = db.execute(ATTEMPTS, params).fetchone()
            rate = "No eligible records"
            if total:
                rounded = f"{100 * complete / total:.1f}"
                if rounded == "0.0" and complete > 0:
                    rate = "<0.1%"
                elif rounded == "100.0" and complete < total:
                    rate = ">99.9%"
                else:
                    rate = rounded.removesuffix(".0") + "%"
            completion = Reading(
                rate,
                f"{complete} of {total} eligible attempts. Follow-up checked through {utc_label(ready_at)}.",
            )
    return WeekSummary(period, bookings, completion)


def render_report(summary):
    return f"""<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Cedar Classes | Weekly bookings</title>
<style>
  * {{ box-sizing: border-box }}
  body {{ margin: 0; padding: 2rem 1rem; color: #1b2c29; background: #edf3ed;
    font: 1rem/1.5 system-ui, sans-serif }}
  main {{ max-width: 48rem; margin: auto; padding: clamp(1rem, 4vw, 2rem);
    border: 1px solid #cddbd1; border-radius: 1rem; background: #fff }}
  h1, h2, p {{ margin: 0 }}
  h1 {{ font-size: clamp(1.7rem, 5vw, 2.35rem) }}
  h2 {{ font-size: 1.05rem }}
  .week, .freshness, footer {{ color: #50655e }}
  .metrics {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 17rem), 1fr));
    gap: .9rem; margin: 1.25rem 0 }}
  section {{ padding: 1.1rem; border: 1px solid #cddbd1; border-radius: .75rem }}
  .reading {{ margin: .35rem 0; color: #14594c; font-size: 1.45rem; font-weight: 700 }}
  footer {{ font-size: .9rem }}
</style>
<main>
  <h1>Cedar Classes</h1>
  <p class="week">Reporting week · {escape(summary.period)}</p>
  <div class="metrics">
    <section aria-labelledby="bookings">
      <h2 id="bookings">Weekly confirmed bookings</h2>
      <p class="reading">{escape(summary.bookings.value)}</p>
      <p class="freshness">{escape(summary.bookings.freshness)}</p>
    </section>
    <section aria-labelledby="completion">
      <h2 id="completion">Booking completion rate</h2>
      <p class="reading">{escape(summary.completion.value)}</p>
      <p class="freshness">{escape(summary.completion.freshness)}</p>
    </section>
  </div>
  <footer>Fictional walkthrough · Cedar-Design-1</footer>
</main>
</html>
"""


def owner_handler(db, owner, password, clock):
    """Create a local fixture handler with a single authenticated owner."""
    expected = b64encode(f"owner:{password}".encode("ascii"))

    class BookingSummaryHandler(BaseHTTPRequestHandler):
        def reply(self, status, text, challenge=False):
            body = text.encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "private, no-store")
            if challenge:
                self.send_header("WWW-Authenticate", 'Basic realm="Cedar Classes"')
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            authorization = self.headers.get_all("Authorization", [])
            header = authorization[0] if len(authorization) == 1 else ""
            scheme, _, credential = header.partition(" ")
            if scheme.lower() != "basic" or not compare_digest(credential.encode("latin-1"), expected):
                self.reply(401, "Sign in as the Cedar Classes owner.", challenge=True)
                return
            if self.path != "/":
                self.reply(404, "Page unavailable.")
                return
            try:
                summary = read_week(db, owner, clock())
            except sqlite3.Error:
                self.reply(503, "The booking summary is temporarily unavailable.")
                return
            self.reply(200, render_report(summary))

    return BookingSummaryHandler


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=0, help="Local port. By default, choose an unused port.")
    args = parser.parse_args()
    password = secrets.token_urlsafe(24)
    with closing(sqlite3.connect(":memory:")) as db:
        initialize(db)
        seed_cedar(db)
        db.execute("PRAGMA query_only = ON")
        handler = owner_handler(db, CEDAR_OWNER, password, lambda: FIXTURE_CLOCK)
        with HTTPServer(("127.0.0.1", args.port), handler) as server:
            print(f"Open http://127.0.0.1:{server.server_port}/", flush=True)
            print(f"Sign in as owner with password {password}", flush=True)
            try:
                server.serve_forever()
            except KeyboardInterrupt:
                pass


if __name__ == "__main__":
    main()
