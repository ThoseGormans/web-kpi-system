# Cedar Classes weekly booking summary

Cedar Classes is a fictional booking service. Its local owner view reads one complete reporting week from in-memory SQLite.

## Run the example

From the repository root, run with Python 3.9 or later.

```sh
python -B examples/cedar.py
```

Open the localhost address printed in the terminal. Sign in as `owner` with the temporary password from that run. Reload the page to read the source again. Stop the server with Ctrl+C.

The fixture clock shows the week of **June 1–7, 2026, UTC**. The confirmation source covers that week through the exclusive cutoff at **June 8, 00:00 UTC**.

| Measure | Result | Counting rule |
| --- | --- | --- |
| B1 v1 · Weekly confirmed bookings | **3 bookings** | Count each of the owner's bookings once in the week it was first confirmed. |
| B2 v1 · Booking completion rate | **Unknown** | Count the owner's eligible starts in the week. Find the share with a linked confirmation in 24 hours. The fixture has no booking starts. |

The server binds to localhost and uses a temporary credential for the fictional owner. The source queries use the authenticated owner's scope. The page shows aggregates and coverage. A live app can adopt the read with its own verified owner session and source checks.

## Check the results

```sh
python -B tests/test_cedar.py
```

The checks cover the original records, weekly cutoffs, retries, the 24-hour window, incomplete data, and the owner read. Weekly summary storage remains an option if the owner needs longer history. The current example reads the source on each visit.
