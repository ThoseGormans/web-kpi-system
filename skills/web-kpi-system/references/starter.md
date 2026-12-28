# Start with the owner's main question

Use this path for a new guided review. Keep the catalog and checks in the working notes. Show the owner one short recommendation. If the purpose is unclear, ask “What do people use your app to do?” Reuse the answer across phases.

## Identify the app

Follow [task selection](selection.md) and the [evidence rules](investigation.md). Describe the product in one sentence. Check the permitted screens, code, records and configuration for the following facts.

- Who completes the main task and what proves it succeeded? Trace one path from the first action to a saved result. A button alone proves intent.
- Is there a web client, mobile client or both? Do they use the same service? Which actions can finish offline?
- Are there accounts, guests, households, subscriptions, payments or multiple organizations? Check the identity and access boundaries.
- Which records, event streams, storage, alerts and reports already exist? Can they prove a complete period?

Label each task Confirmed, Inferred or Unknown. Combine matching rows below and remove duplicates by rule and population. For an unfamiliar product, research the outcome and verify it with the owner. Skip account measures for anonymous products. Never create an identity just to measure a visit.

## Choose the starter set

1. Start with one completed outcome per main task. Add a measure of reach, a measure of repeat use when relevant and one measure of failure. Aim for 3 to 5 **Essential** measures. Prefer a saved result over a view. Keep an important missing measure visible with its gap.
2. Build **Recommended** by adding only measures that change a decision, usually up to 8 total. For HTTP apps include separate optional 5xx and 403 choices. Allow either to be removed. Keep technical diagnostics under the outcome they explain.
3. **Custom** accepts names, additions, removals or individual review. For “all”, show every applicable name grouped by purpose and ask once for that set. Respect narrower requests. If the sets coincide, offer that set and Custom. If none apply, explain the gap and skip selection.
4. Use the [coverage labels](phase-1.md) for each candidate. Distinguish an existing result from a possible calculation. Never describe an unknown count as zero. State the proposed period, time zone, population, audience and important exclusions once. Reuse the app's reporting calendar. If missing, propose the last complete week in the owner's time zone for activity and an end-of-week cutoff for totals.
5. Show the exact Essential names, then the extra names for Recommended. Explain the decision they support. Ask one question. Honor an explicit choice already given for the same list. A general request to recommend KPIs leaves selection open.

### Example with fictional records

> **1 of 6 · Discover**
> Your booking app lets members reserve a class. The booking records show completed bookings and cancellations. The sign-in log covers only the past two days.
>
> For the studio owner, I suggest last week in London time, excluding staff tests.
>
> **Essential** — Confirmed bookings, distinct members booking and cancellations. These help you decide whether to open another class.
> **Recommended** — Also count successful sign-ins, accounts signing in, server errors (5xx) and access denials (403). Last week's sign-ins are unknown. Both error counts need gateway logs.
> **Custom** — Tell me what to add or remove, or review one at a time.
>
> Which set would you like?

Record the exact list shown and the reply in private notes. Set `starterSet` to the chosen set in the report input. Use Custom for a changed list. Set `offered` to false for candidates outside the set unless explicitly declined. Selecting Essential puts only its names in scope. Record other candidates as outside this set in the audit, without inventing declines. Use decision cards for selected and explicitly declined measures only. Preserve the choice and its basis in the register. Prepare the same [complete definitions and report](phase-1.md#prepare-the-report) for selected rules. Resolve shared questions once. Selection authorizes definition only. Obtain approval for the exact checked report before Design.

## Catalog by decision

Use [counting rules](selection.md) and [performance rules](performance.md) before proposing these measures. Never treat this list as a requirement to collect every event.

| When the owner needs to know | Start with | Add when useful |
| --- | --- | --- |
| Who has access? | Total eligible accounts at cutoff | Confirmed registrations, deletions, net growth |
| Can members get in? | Successful interactive sign-ins and distinct accounts signing in | Failed attempts and recovery completions |
| Do they use it? | Distinct accounts completing a useful action | Daily, weekly or monthly active accounts, inactive accounts, feature use |
| Do they return? | Returning active accounts | First useful result, retention after a full return window |
| Does work finish? | Distinct completed tasks | Eligible starts, completion rate, abandonment after an agreed delay |
| Is it fast and reliable? | Failed tasks | Time to usable result, crashes, server errors, access denials |
| Does it pay for itself? | Net receipts by currency | Refunds, recurring fees, measured operating cost per completed task |
| Can I trust the records? | Missing required fields | Duplicate records, late feeds, last complete update |

Three interactive sign-ins by one account give three sign-ins and one account signing in. Ignore renewals and retries. Someone who stays signed in can still be active. Recount unique accounts across the whole window. Never sum daily unique counts to get weekly users.

| App evidence | Main outcome | Possible next decisions |
| --- | --- | --- |
| Store checkout | Paid orders | Review idle carts, refunds and order value |
| Inventory | Households saving a first item | Check active items, receipt coverage and readable exports |
| Booking or repairs | Confirmed bookings or completed jobs | Address no-shows, overdue work and waits |
| Subscription | First paid subscriptions | Review trial conversion, renewals and cancellations |
| Marketplace | Settled transactions | Compare active buyers and sellers |
| Community | Published contributions | Review returning contributors and unanswered posts |
| Content | Completed reads under an agreed rule | Compare article reach and sign-ups |
| AI tool | Usable responses | Investigate failed requests, wait and usage cost |
| Internal workflow | Completed approvals | Inspect backlog and time to completion |
| Mobile or offline client | Confirmed saves | Investigate pending sync, conflicts and crash-free sessions |

For a web and iOS app, distinguish a local save from server confirmation. Count the same synced operation once by its stable key. Keep offline work pending until confirmed. Combine users across platforms only with a permitted shared identity. Mark platform gaps explicitly.

## Resume without repeating the interview

In the private STATUS.md record the phase, app and evidence revision, audience, mode, exact offered sets, chosen IDs and versions, exclusions, time zone, report and design decisions, implementation version, checks, release state, dashboard focus and next open question. On resume verify access and restore the first open decision. Reopen only affected choices when evidence changes. A new rule needs a new version. Keep earlier results tied to the original definition.
