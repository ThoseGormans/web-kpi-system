# Cedar Classes · Phase 1 findings

[Illustrated report](booking-findings.pdf) · [How to start your own review](../docs/BEGINNERS-GUIDE.md)

**The site saved 3 confirmed bookings.** The records cannot show how often people finish a booking.

This fictional example covers 1 task and 2 supplied sources. Version 1 covers the owner’s class bookings from June 1 to 7, 2026, in Coordinated Universal Time (UTC). The count excludes June 8 at midnight and all later activity.

## T1 · Book a class

You can check [the 2 fictional sources](../tests/booking-evidence.json) yourself.

| Evidence | What it shows |
| --- | --- |
| E1 · Owner’s notes | Visitors select a class and submit a booking form. The owner has no booking report, dashboard, or current key performance indicator (KPI). |
| E2 · Confirmation list | The list contains all confirmed bookings for this week. Each row has a distinct booking key and a confirmation time. |

The review examined 1 of 1 supplied tasks and 2 of 2 supplied sources. The website, app code, and live records remain unexamined.

## Check the available records

| Confirmation date | Distinct bookings |
| --- | ---: |
| June 2 | 1 |
| June 5 | 2 |
| Other dates in the week | 0 |
| **Total** | **3** |

No current KPI rule or reported total is available for comparison. The 3 confirmations are a count from the supplied list. The owner has not approved a rule.

## Findings review

The number of attempts is **Unknown**. A saved confirmation alone cannot show how many visitors stopped before they booked. Check whether the booking service records each attempt and links it to a confirmation.

## Continue when ready

> Use $web-kpi-system to continue to phase 2 from the Cedar Classes register, version 1. Use the same dates and owner scope. Suggest the first booking measure and explain how I could use it.
