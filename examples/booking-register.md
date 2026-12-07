# Cedar Classes · Phase 1 findings

[Illustrated report](booking-findings.pdf) · [How to start your own review](../docs/BEGINNERS-GUIDE.md)

**The site saved 3 confirmed bookings.** The records cannot show how often people finish a booking.

This fictional example covers 1 task and 2 supplied sources. Version 2 covers the owner’s class bookings from June 1 to 7, 2026, in Coordinated Universal Time (UTC). The count excludes June 8 at midnight and all later activity.

**Application type** · Class booking service. The description and evidence come from the owner’s notes (E1).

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

## Recommended KPIs in priority order

Each definition is a proposal for phase 2. The owner has not approved these changes.

### 1. B1 · Weekly confirmed bookings

| Field | Proposed rule version 1 |
| --- | --- |
| Category | Bookings |
| Audit result | New KPI. E2 supports 3 confirmed bookings this week. |
| Definition | Count distinct bookings first confirmed in the UTC week from Monday through Sunday. Count each booking once, even after a retry. |
| Page and reader | Proposed owner booking summary. Identify its actual route and confirm access before implementation. |
| Source | Use the complete owner-scoped confirmation list. E2 supplies bookingKey and confirmedAt. Verify the first confirmation time in the actual app. |
| Implementation | On the server, filter confirmations by owner and first confirmation time. Count distinct booking keys. Show the weekly count and dates. |
| Validation | Expect 3 for E2. Add a repeated row, a booking from another owner, and a June 8 booking. The count must stay 3. |
| Owner action | Check which classes need more sessions when weekly demand rises. |

**Draft phase 3 prompt**

> Use the attached Cedar Classes register, version 2 (`booking-register.md`). Read B1 version 1 and its phase 2 implementation approval. Ask for the entry or approval record if either is missing.
>
> Implement B1 version 1 on the private owner booking summary. Verify the page and server access check in the app. Count weekly bookings by distinct key and first confirmation time.
>
> Apply the approved UTC week and owner scope. Expect 3 distinct confirmations in E2. A retry, another owner, and a June 8 booking must leave the total at 3.

### 2. B2 · Booking completion rate

| Field | Proposed rule version 1 |
| --- | --- |
| Category | Conversion |
| Audit result | Data missing. E1 and E2 have no count of attempts or link from an attempt to a booking. |
| Definition | Percent of distinct attempts started in the UTC week with a confirmation within 24 hours of starting. Allow 24 hours after the week ends. |
| Page and reader | Proposed owner booking summary. If approved, record starts on the public booking form. Keep the results private to the owner. |
| Source | Find an existing attempt key and start time. If missing, propose a new attempt record and a link on the confirmation. |
| Implementation | After approval, keep one key across retries. Link each confirmation to its attempt. Divide completed attempts by eligible attempts. |
| Validation | With 4 eligible starts and 2 linked confirmations, expect 50%. With missing starts, expect Unknown. An empty eligible group has no rate. |
| Owner action | Investigate the form when completion falls. Compare only weeks with complete attempt and confirmation records. |

**Draft phase 3 prompt**

> Use the attached Cedar Classes register, version 2 (`booking-register.md`). Read B2 version 1 and its phase 2 implementation approval. Ask for the entry or approval record if either is missing.
>
> Implement B2 version 1 on the private owner booking summary. Verify the page and server access check in the app. Link each distinct booking attempt to its confirmation.
>
> Keep the UTC start-week cohort and 24-hour completion limit. Expect 50% from 2 completions among 4 eligible starts.
>
> Missing starts give Unknown. An empty cohort has no rate.

## Continue when ready

> Review the Cedar Classes recommendations from version 2 in phase 2. Show me 1 rule and its page at a time.
