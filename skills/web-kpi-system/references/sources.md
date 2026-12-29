# Trace each result to its source

## Start in phase 1

For each applicable feature found in the app and code, identify the record that proves the outcome. Record the period it covers and the person allowed to read the result. Start with an existing record, read operation or log. For example, the checkout flow and its handler can establish support for subscription payments. If no permitted records confirm settlement, the number of settled payments remains **Unknown**.

Record what the app saves today. Check the relevant timestamp, access scope, and coverage before promising a number or history. A current snapshot can support today's total and leave last month's additions **Unknown**.

Use the feasibility labels in the [register](register.md).

- **Measurable now**. The permitted records support the rule for the stated scope and period. Record a value only if it has evidence.
- **Needs a small collection change**. Identify the missing field or event and where the app could record it. Give one practical check. Earlier results remain **Unknown** without other evidence.
- **Needs substantial work or unavailable access**. Explain the gap and its effect. Present the work as a separate scope decision. Continue with independent measures.

Name the minimum change needed. For a complete source, this can be “None.” Do not treat new permissions, infrastructure, or reconstruction of missing history as routine collection changes.

## Find the records

| Source | What it can prove | Check before use |
| --- | --- | --- |
| Database record | A saved order, booking, or item | Outcome, key, creation or completion time, access filter, and retention. Current records may omit deletions. |
| Application or gateway logs | A sign-in outcome or final HTTP response | Eligible events, retries, sampling, and period coverage. Count each final 503 once. A request with no response has no confirmed status. |
| Files or object storage | A completed output when the stored evidence meets the agreed success rule | A filename alone can represent a partial upload. Current objects cannot establish the count of removed outputs. |
| Service report or API | Recorded outcomes within the reported scope | Pagination, access limits, filters, cutoff, units, and source of the reported total. |
| Error reports | Faults recorded for the covered clients and releases | One fault can produce several log entries. A severity label alone cannot prove a crash. |

When combining sources, match the account, record keys, period, and rule version. Use identifiers only inside the authorized environment. A missing input affects only the measures that depend on it.

If an expected update is overdue, show **Late data** for the missed update. Keep any previous result with its original cutoff. Show **Unknown** when evidence does not cover the period. Complete records with no qualifying outcome support **0**. For a rate with an empty eligible population, use **No eligible records**.

Use safe evidence references. Keep credentials, private customer records, raw search terms, request contents, and signed links out of artifacts.

## Example for Azure Cosmos DB for NoSQL

When the project uses this API, check the existing authorized server read, document type, account filter, partition key, item ID, and timestamp. Partition membership alone does not prove customer access. Verify the periods and changes the records retain before proposing a historical count. Use an existing permitted aggregate where possible. [Partition keys](https://learn.microsoft.com/en-us/azure/cosmos-db/partitioning) · [Change feed modes](https://learn.microsoft.com/en-us/azure/cosmos-db/change-feed-modes)

## Carry the findings through phases 2 to 6

For [later updates](phase-7.md#find-what-changed), keep a stable alias for each source and list the rules that depend on it. A changed report filter, job schedule or timestamp can affect several pages. Check each affected result against its own reporting period.

In Phase 2, take the proposed source and rule from the baseline for the KPI under review. Record the owner's decision. In Phase 3, use the approved rule and permitted source for the authorized change. Update the working plan when new evidence changes feasibility. A query, passing fixture, or stored output alone cannot confirm the live KPI. Use the [verification procedure](investigation.md#check-a-kpi).

The dashboard source file uses these separate schema labels. Preserve them when reading older files. Trace each chosen measure during [guided setup](phase-6.md).

| Source status | Meaning for the dashboard guide |
| --- | --- |
| Traced | The records, fields, read method, and calculation are known. Access and live result checks are separate. |
| Partial | Some details are known. Name the missing link or coverage. |
| Unknown | No reliable source has been identified for the rule. |

## Prepare the private source file

For the offline dashboard builder, create a temporary file in JavaScript Object Notation (JSON). Include only permitted, sanitized metadata. Omit credentials, raw records, account identifiers, private addresses, and signed links.

Copy `scope`, `audience`, `period`, `asOf`, and `fictional` from the dashboard input. Add an `items` list with 1 entry per measure, including hidden numbers and suggestions. Do not add other fields at the top level.

This file supports the [offline builder](dashboard.md#prepare-the-file). The separate [setup plan](connected.md#use-a-saved-setup-plan) lists the owner's selected numbers and preferred sources. It cannot establish what the records contain.

For each entry, copy `id`, `version`, `period`, `unit`, and `rule` exactly. Add `status` and the 7 text fields below. Limit each of those 7 fields to 1500 characters.

| Field | What to put in the private guide |
| --- | --- |
| `evidence` | Evidence references, environment, and version. Distinguish observed, supplied, inferred, and proposed details. |
| `records` | Safe source name, fields, keys, timestamp, record state, and links. Name the evidence that confirms completion. |
| `calculation` | Steps or a named query. Specify filters, exclusions, duplicates, both counts for a rate, units, and rounding. |
| `read` | Existing or proposed server operation, role, account limit, and minimum permission. Give setting names only where needed. |
| `refresh` | Frequency, time zone, boundaries, cutoff, expected delay, and action when a read fails. |
| `test` | Fictional inputs, independent expected result, and a failure or access test. Mark untested steps. |
| `next` | Missing evidence or next check, responsible role, and any permission still needed. |

For missing details, write **Unknown** and name the specific gap. Never guess a field or fabricate test results. Use the [builder](dashboard.md#prepare-the-file) to check that the 2 inputs correspond.

### Include the ongoing feed plan

Use this section for ongoing updates. Copy the selected rule's `dashboardFeed` object into its private source entry. Use the approved details. A compact KPI register or a one-time dashboard can omit this object.

| Feed field | What the plan records |
| --- | --- |
| `current` | What the app collects today. State whether the available records support this rule. |
| `source` | The records, fields, keys, and access scope for the ongoing count. |
| `proposed` | What to keep, add, or change for the feed. Identify the event or saved outcome that proves completion. |
| `refresh` | When records arrive, when the total updates, and when an update counts as late. |
| `history` | What to keep, at which interval, for how long, and with whose approval. |
| `backfill` | Which earlier periods can be calculated, which are missing, and when reliable collection can start. |
| `infrastructure` | Which existing job or storage can serve this app rule. Record any missing dependency for a separate decision. |
| `operations` | Who checks failed or late updates and what that person does next. |
| `verification` | How to compare a new total with an independent count and test missing, late, or repeated records. |
| `collection` | Which operation reads each source, what it reads, and when. Identify any proposed instrumentation or collection job. |
| `resultStore` | Where the calculated result and its history live. Give the scope, period, rule version, status, and last successful update. |
| `retrieval` | How the dashboard gets permitted results. Give the server read or approved export, its access checks, and its response fields. |

When supplying this object for a new feed assessment, use all 12 fields. Archived version 1 plans use the first 9 fields. Each field accepts 1 printable paragraph of up to 300 characters in the Phase 1 PDF character set (Windows-1252).

Before building the dashboard, match the source, calculation, and collection method to the approved rule. Identify missing approvals in a draft. Put the assessment under the same KPI ID and rule version in the private guide.

For batch collection, keep a separate checkpoint for each source and access scope. Save the checkpoint after the results are stored. Use a stable result key so a retry updates the same summary. Include the account, KPI, rule version, period, and approved grouping in that key.

If several measures need common history, consider a shared store for their summaries. Reuse a suitable existing store or protected read when it meets the need. For live results, a common server API can check access and return permitted totals, coverage, and freshness for each KPI.

Track missing or late input per source. If a result needs 2 sources and 1 is missing, label that result **Unknown**. Keep totals with independent evidence. An overdue update can leave a previous verified result available at its original cutoff.

For example, the owner may request 365 days of daily totals. Record that request and the retention decision under `history`. Under `backfill`, state the earliest period supported by complete evidence.

If no plan exists, identify the missing details and responsible role in `next`. Older source entries can omit `dashboardFeed`. A request for an offline copy gives no authority to start collection.

The builder checks the required fields and matching labels. It cannot verify evidence, detect all sensitive content, or authorize a read. Review both files before delivery.
