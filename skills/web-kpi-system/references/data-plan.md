# Agree on where the numbers come from

Start the [implementation plan](review.md#short-implementation-plan) with the approved definitions and [source checks](sources.md). Explain one recommended path in the owner's words. Offer an alternative only when the difference matters. Ask the owner about missing history, access, cost or freshness if the answer changes the plan.

## Choose the simplest source that proves the rule

| Evidence in this project | First choice | Check before adding anything |
| --- | --- | --- |
| Current business state in SQL, Supabase, Firestore or Cosmos DB | Reuse a scoped query or an existing report | Indexes, read costs, deletes, status history and cutoff consistency |
| Authentication, payment or analytics provider | Read confirmed events or permitted reports | Retention, pagination, duplicate delivery, renewals, refunds and export rights |
| Service logs such as CloudWatch or Application Insights | Filter structured outcomes at one observation point | Sampling, redaction, rotation, delays and request retries |
| Files in Blob Storage, S3 or a private folder | Process completed files from a manifest | Missing partitions, replacement files, schema version and completion marker |
| Small local app | Read its SQLite database or a completed structured export | Device scope, backup, encryption and whether any other devices contribute |
| Static site | Reuse approved aggregate analytics | Consent, blocked events and limits on identifying repeat visits |
| Offline mobile app | Reuse local completion records for device measures and confirmed sync records for shared measures | Retry key, original action time, server receipt time and clock differences |
| Repeated costly reads or history shorter than the chart | Keep approved period summaries in an existing protected store | Which measures can be combined, late corrections, retention and who can read them |

For a current count, read the existing records when that is sufficient. For an action that leaves no history, propose a minimal event only after checking existing logs. For trends, reuse complete history or save a dated summary. A current row cannot prove yesterday's status. A file's presence cannot prove a successful import. Never introduce a new service merely to show a chart.

## Give the owner a choice

In this fictional example, the owner has chosen two measures.

> **Choose · 100% reviewed (2 of 2)**
>
> I can count bookings from your database. Your sign-in logs expire after two days. I suggest keeping daily sign-in totals for 90 days in the same private database. This gives you a trend starting with the first complete day. It cannot recover last month or count unique members across days. Only studio administrators would see it.
>
> This adds one daily job and about 90 rows per studio per measure. I need your provider rates to estimate the cost. Would you like this plan, or would you prefer to keep only the two days already available?

Give actual limits for the project. Estimate rows as periods × measures × permitted groups. Include read volume, job frequency, storage, transfer and retention. Mark unknown costs. Compare a shorter window or slower refresh if useful. Keep the plan separate from permission to implement, export or release.

## Record the design once

Add a private data plan to the [decision history](review.md). Link it to the register's source assessment. Group identical reads. Record these fields for each approved KPI and rule version.

- **Read** — authority for the result, evidence, source alias, scope, permitted reader, record grain, fields, event key and clock.
- **Collect** — existing query or proposed change, successful outcome, exclusions, duplicate handling, late arrivals, gaps and earliest complete period.
- **Store** — raw history and summary location, retention for each, deletion handling, backup, cost, operator and recovery steps.
- **Serve** — server-side role and tenant check, period and zone, refresh schedule, latest complete cutoff, stale behavior and independent comparison.
- **Decide** — keep, approve, revise or defer each listed change. Record the actual reply. A group approval covers its listed versions and scope only.

If a gap changes the definition, return that rule to Discover. If a source cannot support an approved rule, keep its value Unknown. A declined storage change does not authorize an alternative.

## Implement and prove the path

When [maintenance](phase-7.md) finds a new outcome, first check whether an approved source already records it. For a refund wait time, confirm that both approval and full payment have reliable times. A count of refunds alone cannot establish a duration.

1. Reuse the approved project stack. Record the smallest allowed event after the outcome commits. Prefer a stable operation key, outcome, event time, received time and permitted scope. Add a scoped account key only when needed. Exclude secrets, free text, payloads and personal details.
2. Make retries safe with a unique key per scope and operation. Keep failed attempts separate. Reconcile late events using the approved event clock. For a summary replace the affected period atomically by scope, rule version, interval and permitted dimensions. Never increment it again on a rerun.
3. Read half-open periods from start inclusive to end exclusive in the approved time zone. Store unambiguous instants. Recompute rates from totals and unique counts from eligible keys. Publish only complete windows. Keep prior versions separate.
4. Compare with an independent count before release. Test a duplicate retry, late sync, two tenants with matching keys, partial logs, a period boundary, denied access and an empty period. Record expected, actual and the evidence revision.
5. For test release, identify the tested build, destination, migration, job owner, previous working reader and rollback. Verify one permitted result and a denied read after release. If the feed fails, pause the job, mark the affected period late and recover the previous reader under the approved plan. Preserve evidence and avoid deleting source data.

See the [refresh adapter](refresh.md) for a local example. Use [delivery](delivery.md) for implementation, validation and release decisions.
