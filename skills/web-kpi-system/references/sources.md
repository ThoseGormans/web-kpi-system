# Trace each result to its source

For each key performance indicator (KPI), trace the count back to its records.

- Which record proves the outcome?
- How can an authorized person repeat the count?
- What would make the result wrong or incomplete?

## Start in phase 1

1. Record the evidence version, environment, client, role, and permitted scope.
2. Follow the action through the server access check to the saved outcome.
3. Trace each existing report back through its calculation to the records it reads.
4. Identify the source that can confirm each part of the rule. Explain conflicts between sources.
5. Add source details and verification limits to the private [register](register.md). Link the evidence to the decision ID, KPI ID, and rule version. Use a plain source description on the owner's card.
6. Record what you examined, what the owner supplied, what you inferred, and what you propose.

For each candidate, record where the data comes from, which fields it uses, its timestamps, and who can read it. Check whether records persist across sessions.

Check sampling, retention, late events, missing clients, and the observation window. A current snapshot can support a total today while leaving past activity unknown.

For a visible result, check the client records for the point when the user could act. Record network and server durations separately. Describe missing evidence as a measurement gap.

Keep raw search terms, private record contents, passwords, and tokens out of collection proposals and review files.

Use safe references such as a project file and line, a report name, or an evidence identifier. A product name or installed library alone cannot identify the records, fields, or active connection.

Prefer an existing, authorized report or server operation that returns the required totals. If it omits a condition, identify the missing field or propose a separate calculation. Never change an existing report during the review.

Trace each application alert and dashboard to its source. A configured alert proves that the rule exists. Check its event history if the owner needs to know whether it fired. Record the permitted audience by role. Omit private addresses, account IDs, and notification destinations.

For critical HTTP results, identify the final status returned for each eligible application request. Count final 5xx replies and final 403 access denials separately. Match client and server records for the same request where possible. Keep a connection failure without a response separate from a confirmed status. A missing reply or a 403 alone cannot establish its cause.

## Find the records

| Source | What to identify | Common limit |
| --- | --- | --- |
| Database | Table, view, or container. Record type, key, status, timestamp, and account filter. | Current records can omit earlier changes or deletions. |
| Logs or analytics | Stream, event, task key, event time, receipt time, and outcome. Check sampling and retention. | A click, retry, or accepted request cannot prove completion. |
| Application errors and crash reports | Error type, original severity, app release, occurrence key, and handling outcome. Check which releases and devices supplied records. | One fault can produce several log entries. A crash count needs evidence that the application process stopped abnormally. |
| Files or object storage | File list, object key, version, ownership, and proof of the required state. | A reference can exist after the file disappears. Presence alone cannot prove readability. |
| Service or application programming interface (API) | Read operation, response fields, filters, version, page limits, and update delay. | A partial response can omit records. A retry can repeat them. |
| Reports, exports, or spreadsheets | Report or sheet, columns, units, period, filters, export time, and access limits. | A reported total alone cannot identify the underlying fields or verify its own value. |

For another source, identify the equivalent records and read operation. Use current provider documentation for technical setup. Use project evidence for the actual schema and rules.

For a severity-based alert, check which app logger sets the level and how the collector maps it. Preserve the original label in the private rule. Use an error type or a safe evidence reference in reports. Keep raw messages, stack traces, and request contents out of dashboard data. [OpenTelemetry severity fields](https://opentelemetry.io/docs/specs/otel/logs/data-model/#severity-fields)

When you combine sources, name the keys on both sides. Include the account in every link. Count each eligible outcome once.

State how you handle retries, missing links, duplicate rows, and corrections. Require compatible cutoffs and complete reads across all pages. Do not combine unrelated accounts, periods, currencies, or rule versions.

A missing record in an incomplete list is **Unknown**. Use **Late data** when an expected update is overdue. Use **No eligible records** for a rate with a confirmed empty denominator.

Show zero only when complete evidence confirms zero. If a source fails, identify the affected measures. Keep independently supported results.

## Example for Azure Cosmos DB for NoSQL

Confirm the project uses this API before you use these steps. A database name alone cannot confirm the API.

1. Find the active server operation, container, document type, and [partition key](https://learn.microsoft.com/en-us/azure/cosmos-db/partitioning).
2. Derive the permitted account from the verified session and membership. Enforce it even when several accounts share a partition.
3. Identify each document by its full partition key and item identifier within the container.
4. Use the narrowest supported read. Use [parameters](https://learn.microsoft.com/en-us/azure/cosmos-db/nosql/query/parameterized-queries) for values and fixed field names for queries.
5. Check the status, archive rule, receipt time, and links to other sources.
6. Check whether the project retains a complete snapshot or history for each requested period.

The [latest version change feed](https://learn.microsoft.com/en-us/azure/cosmos-db/change-feed-modes) can omit intermediate updates and deletes. Do not derive earlier balances from current documents without sufficient history.

Prefer a server identity with [read access to the required data](https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-connect-role-based-access-control). Check the application role and account separately. Estimate the read cost before proposing a repeated scan.

## Carry the findings through phases 2 to 6

For each rule, select a source status. Record permission, value checks, and connection tests separately.

| Status | Evidence |
| --- | --- |
| **Traced** | Evidence identifies the required records, fields, read method, and calculation for this scope. |
| **Partial** | Some sources are known. Identify the missing field, link, history, or proof of completion. |
| **Unknown** | No reliable source is known for this rule. Name the first check and responsible role. |

A traced source can be offline. The latest result can still be unknown. A proposed connection remains **Prepared only** until someone applies it.

If supplied records support **Traced** or **Match**, state that the check covers those records only. Matching totals alone cannot confirm which rule or server operation produced the original report.

For each new or changed rule, repeat the trace. Compare current and proposed results with the same permitted inputs. Keep past definitions and identify any break in comparisons.

In Phase 1, explain each recommendation's possible source. For a selected KPI, record the source, proposed page changes, and measurement gaps in the final report and register. In Phase 2, reuse those approved definitions and sources. Review only open decisions about implementation.

In Phase 3, use the approved sources and fields in the local app changes. In Phase 4, reconcile each page result with an independent count. Log any bugs, fixes, and retests.

In Phase 5, identify each user test and its expected result for the authorized environment. Record the deployed version and the owner's test status.

In Phase 6, match each selected feed plan to its KPI ID, rule version, scope, and audience. Copy its instructions into the private dashboard guide. Recheck the current source and available history at the dashboard cutoff.

If the evidence has changed, record the difference and next check. Keep the approved plan until the owner reviews the change. If the owner supplied names alone, describe each missing source and the first check.

Check all dashboard fields, including the counting rule and owner notes. Exclude private field names from the dashboard. If a permitted description would change the rule, withhold the measure from the file.

## Prepare the private source file

Create a separate temporary file in JavaScript Object Notation (JSON). Include only permitted, sanitized metadata. Omit credentials, raw records, account identifiers, private addresses, and signed links.

Copy `scope`, `audience`, `period`, `asOf`, and `fictional` from the dashboard input. Add an `items` list with 1 entry per measure, including hidden measures. Do not add other fields.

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

A feed supplies updated records or totals to a dashboard. Copy the selected rule's `dashboardFeed` object into its private source entry. Use the matching Phase 1 plan and its recorded decision.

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

Use all 12 fields for a new assessment. Archived version 1 plans use the first 9 fields. Each field accepts 1 printable paragraph of up to 300 characters in the Phase 1 PDF character set (Windows-1252).

Before building the dashboard, match the source, calculation, and collection method to the approved rule. Identify missing approvals in a draft. Put the assessment under the same KPI ID and rule version in the private guide.

For batch collection, keep a separate checkpoint for each source and access scope. Save the checkpoint after the results are stored. Use a stable result key so a retry updates the same summary. Include the account, KPI, rule version, period, and approved grouping in that key.

If several measures need common history, consider a shared store for their summaries. Reuse a suitable existing store or protected read when it meets the need. For live results, a common server API can check access and return permitted totals, coverage, and freshness for each KPI.

Track missing or late input per source. If a result needs 2 sources and 1 is missing, label that result **Unknown**. Keep totals with independent evidence. An overdue update can leave a previous verified result available at its original cutoff.

For example, the owner may request 365 days of daily totals. Record that request and the retention decision under `history`. Under `backfill`, state the earliest period supported by complete evidence.

If no plan exists, identify the missing details and responsible role in `next`. Older source entries can omit `dashboardFeed`. A request for an offline copy gives no authority to start collection.

The builder checks the required fields and matching labels. It cannot verify evidence, detect all sensitive content, or authorize a read. Review both files before delivery.
