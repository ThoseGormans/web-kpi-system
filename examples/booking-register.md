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
| What it measures | Count each booking once in the week of its first confirmation. Use Monday to Sunday in Coordinated Universal Time (UTC). |
| How to use it | Use the count to decide which classes need more sessions. |
| What we found | New measure. The booking list (E2) shows 3 confirmed bookings this week. |
| Category | Bookings |
| Where to show it | Proposed page for the owner. Find the private booking summary and see who can open it. |
| Where to get data | Use the owner's full booking list. In E2, bookingKey identifies a booking and confirmedAt gives the confirmation time. Verify the first confirmation time in the app. |
| What to change | On the server, select this owner's bookings by first confirmation time. Count each booking identifier once. Show the total and the week. |
| How to test it | Expect 3 for E2. Add a repeated booking, another owner's booking, and a June 8 booking. The count must stay 3. |

**Draft phase 3 prompt**

> Use the attached Cedar Classes register, version 2 (`booking-register.md`). Read B1 version 1 and its phase 2 implementation approval. Ask for the entry or approval record if either is missing.
>
> Implement B1 version 1 on the private owner booking summary. Verify the page and server access check in the app. Count weekly bookings by distinct key and first confirmation time.
>
> Apply the approved UTC week and owner scope. Expect 3 distinct confirmations in E2. A retry, another owner, and a June 8 booking must leave the total at 3.

### 2. B2 · Booking completion rate

| Field | Proposed rule version 1 |
| --- | --- |
| What it measures | Count each attempt once in its start week in Coordinated Universal Time (UTC). What percentage had a confirmation within 24 hours of starting? Wait 24 hours after the week ends. |
| How to use it | Test the form if the rate falls. Compare weeks only when both have complete records. |
| What we found | Missing data. We cannot count attempts or match them to confirmed bookings. |
| Category | Conversion |
| Where to show it | Proposed page for the owner. Show results on the private booking summary. With approval, record when people start the public booking form. |
| Where to get data | Look for a saved attempt identifier and start time. If either is missing, propose recording it and linking the confirmation to that attempt. |
| What to change | After approval, keep the same attempt identifier for retries. Match confirmations to attempts. Divide completed attempts by all eligible attempts and multiply by 100. |
| How to test it | With 4 attempts and 2 timely confirmations, expect 50%. If records are missing, show Unknown. If nobody started a booking, there is no rate. |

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
