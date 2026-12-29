# Cedar Classes weekly booking summary

[Web KPI System](../README.md) · [All examples](EXAMPLES.md) · [Studio dashboard](STUDIO.md)

**Cedar Classes confirmed three bookings. What share of booking attempts succeeded?** The fictional service knows the booking total. It lacks records of how many bookings people started, so the percentage stays **Unknown**.

## Run the example

From the repository root, run with Python 3.9 or later.

```sh
python -B examples/cedar.py
```

Open the local address printed in the terminal. Sign in as `owner` with the temporary password from that run. Keep the password private. Reload the page to read the source again. Stop the server with **Ctrl+C**.

The report covers **June 1–7, 2026, UTC**. A confirmation at **June 8, 00:00 UTC** belongs to the next week.

| Measure | Result | Counting rule |
| --- | --- | --- |
| B1 v1 · Weekly confirmed bookings | **3 bookings** | Count each of the owner's bookings once in the week it was first confirmed. |
| B2 v1 · Booking completion rate | **Unknown** | Count the owner's eligible starts in the week. Find the share with a linked confirmation in 24 hours. The fixture has no booking starts. |

The example runs only on your computer. It reads the signed-in owner’s records from an in-memory SQLite database and displays totals and coverage. A live app needs its own sign-in, access and [source checks](IMPLEMENTATION.md).

## Check the results

```sh
python -B tests/test_cedar.py
```

The checks cover the original records, weekly cutoffs, retries, the 24-hour window, incomplete data, exact 0% and 100% results and owner access. This example reads the source on each visit. The owner can choose whether to keep weekly summaries for a longer history.

## If the booking form starts recording attempts

Ask **“Update my dashboard. Can we calculate the booking completion rate now?”**

[Review the change](MAINTENANCE.md) against B2. Check that each start can be matched to a confirmation and that the full 24 hours have passed. Keep earlier weeks with missing starts **Unknown**.

If the completion rate already has a widget, check that one first. A new way to collect the same number does not need a second card.
