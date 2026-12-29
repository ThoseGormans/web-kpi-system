# Private dashboard guide

**Open your offline copy in a browser.** Pick one number and select **Details** to see how it was counted.

## Phase 7 · Continual KPI monitoring

Ask your assistant, “Check for new KPIs whenever we change a page.” During that work, the assistant checks what the app records. In the updated copy, open the page you want. Select **Add KPI → New suggestions**. Select **Add** to place a widget on that page. To check your existing numbers, ask **Check my dashboard**.

## Optional · Build a live dashboard with AI

Say “Help me build a live dashboard using my current setup.” Your assistant can check your existing app, sign-in and reports. It can ask for missing details one at a time and show you a plan. You choose whether to connect your records.

Keep this guide, your dashboard and any setup plan private. The dashboard file includes hidden numbers and suggestions. Use the sign-in screen for your service. Keep passwords out of chat.

~~~text
Dashboard  Daily shop measures
Role  Operators authorized to view this shop.
Scope  Bracken Paper Shop
Period  12 November 2026 UTC
Cutoff  13 November 2026 at 01:00 UTC
Display  Numbers
~~~

This example uses fictional data. Use it for practice.

Select **Add page** to group related numbers together.

For a new number, select **Add KPI**. Select **Create a KPI**. Describe what you want to count.

## Compare a result with your records

1. Select **Details** for 1 measure in the dashboard.
2. Find the same measure and rule version below.
3. If you have the records, repeat the calculation for the same period and group.
4. Compare your result with the original result in **Details**.
5. If records are missing or the results differ, follow **Next check**.

## Measures

**Pending** means the owner still needs to choose a rule. **Check** applies to the original result. If you enter a different value, it stays **Unverified**.

**Source status** tells you what the review found.

- **Traced** means the guide identifies the records, fields, access method, and calculation. Test the connection separately.
- **Partial** means the review found a possible source. A field or step is missing.
- **Unknown** means the source is unclear.

The feed plan explains how each measure can receive new data. **Past coverage** gives the periods you can use now. Check the owner's approval before changing collection, storage, or retention.

Before you build a live dashboard, confirm each measure's approved source, calculation, and collection method. Use the source records to verify a result independently.

If several measures need a shared history, consider storing their permitted summaries together. The server can return those totals through one application programming interface (API). Verify the reader's role and account on every request.

After you store a batch of results, record where to resume for that source. This is its checkpoint. A retry must leave one result per account, measure, rule version, period, and permitted group.

Find each source's cutoff and last successful update. Mark an affected result **Unknown** for missing evidence or **Late data** for an overdue update. Keep every result you can still verify.

### Data Source & Implementation Assessment

~~~text
Measure  HTTP server errors today
Rule  Count distinct storefront requests whose final gateway reply had status 500
    | through 599. Show the 503 count as a subset.
Unit  replies
Period  12 November 2026 UTC
Result status  Unknown
Check  Unverified
Approval  Pending
Source status  Partial
How to test  Expect 3 errors among 5 replies in E1, including 2 with status 503. A
    | duplicate export must leave all three counts unchanged.
Next check  E1 covers one minute. Verify unsampled daily exports against the gateway
    | counter.
Evidence  E1 covers 12:00 to 12:01 UTC on November 12. It confirms 3 errors among 5
    | replies, including 2 with status 503. The daily count is unknown.
Records and fields  The restricted gateway export records shop, request key, finish
    | time, traffic class, and final HTTP status.
Calculation  Group final replies by shop and request key. Count 500 through 599, count
    | the 503 subset, and retain all eligible replies as context.
Read access  Proposed read-only dashboard API. Check the operator's shop access on
    | every request.
When to update  Check every 5 minutes. Mark an open day provisional and flag the feed
    | stale after 15 minutes without a checked export.
Identifier  H1
Version  1
Category  Service reliability
Visibility  Shown
Page  Overview
Current setup  E1 contains the five final replies for a controlled minute. The
    | operator currently searches the gateway log by hand.
Source and fields  Use the gateway's restricted final-response export. Select the
    | shop, request key, completion time, traffic class, and final status.
Proposed changes  After approval, group replies by UTC day. Save errors, the 503
    | subset, the eligible total, and the latest complete time.
Refresh schedule  Check every 5 minutes. Mark an open day provisional and flag the
    | feed stale after 15 minutes without a checked export.
History to keep  The fictional gateway setting retains raw exports for 7 days. The
    | operator requests 365 days of checked daily counts.
Past coverage  Reconcile available exports with the gateway counter. Older days need a
    | verified archive. Leave unsupported dates unknown.
Systems needed  Propose reusing the shop's export reader. Check access, transfer
    | charges, and database capacity before approval.
Who maintains it  The service operator would retry a missing file before expiry. Mark
    | the day incomplete when the export and gateway totals disagree.
How to check it  Replay the same export twice. Verify 3 errors, including 2 with
    | status 503, among 5 eligible final replies.
Collection method  Read completed export files in order every 5 minutes. Resume at the
    | last checked file. Deduplicate overlapping exports by request key.
Result storage  Propose ShopKpiDaily in the existing SQL Server reporting database.
    | Replace one row per shop, KPI, rule version, and UTC day. Keep counts, coverage,
    | and update time.
Dashboard access  The shared reporting reader checks the signed-in operator's shop
    | access. It returns only the requested KPI, rule version, date, counts, coverage,
    | and update time. For H1, return the daily 5xx errors, the 503 subset, and
    | eligible replies.
~~~

### Data Source & Implementation Assessment

~~~text
Measure  Orders created today
Rule  Count distinct customer orders first created for this shop on the UTC day. Use
    | the original creation time regardless of payment time.
Unit  orders
Period  12 November 2026 UTC
Result status  Available
Check  Match
Approval  Pending
Source status  Traced
How to test  Expect 3 November 12 orders. Exclude a November 11 order paid November
    | 12. Extra order lines and later payment updates leave the count at 3.
Next check  Only November 12 was checked. Verify older creation times and
    | deleted-order history before expanding the range.
Evidence  E2's complete November 12 header list contains 3 new orders. The operator
    | checked it at 00:10 UTC on November 13.
Records and fields  Read the shop's SQL Server Orders table through an approved
    | reporting view. Use shopId, orderId, createdUtc, and isTest.
Calculation  Filter by shop and production orders with createdUtc at or after midnight
    | and before the next midnight. Count distinct nonempty order IDs.
Read access  Proposed read-only dashboard API. Check the operator's shop access on
    | every request.
When to update  Propose a 15-minute refresh and a closing check after midnight. Show
    | stale after 45 minutes without a successful read.
Identifier  O1
Version  1
Category  Sales operations
Visibility  Shown
Page  Overview
Current setup  The operator can count headers in the order ledger. E2 confirms 3
    | creations for the full UTC day.
Source and fields  Read the shop's order records in SQL Server. Each record gives the
    | order number, the original creation time, and whether it was a test order.
Proposed changes  After approval, replace the current day's count after each query.
    | Recount recently corrected dates before publishing a final value.
Refresh schedule  Propose a 15-minute refresh and a closing check after midnight. Show
    | stale after 45 minutes without a successful read.
History to keep  E2 covers one full day. Older header retention is unknown. The
    | operator requests 365 days of checked totals.
Past coverage  Query older headers only for days with complete creation and deletion
    | history. Confirm totals against the daily order ledger.
Systems needed  Reuse the existing SQL reporting database and scheduler if capacity
    | permits. Check query load and read-only permissions before approval.
Who maintains it  The sales operator would retry failed counts and record the latest
    | complete day. Never replace a checked count with a failed query.
How to check it  Compare the daily count with the full order ledger. Test an older
    | paid order, a repeat line, and the next day's midnight boundary.
Collection method  Query the read-only SQL Server reporting view every 15 minutes.
    | Count distinct order IDs inside the shop and UTC date bounds.
Result storage  Propose ShopKpiDaily in the existing SQL Server reporting database.
    | Replace one row per shop, KPI, rule version, and UTC day. Keep counts, coverage,
    | and update time.
Dashboard access  The shared reporting reader checks the signed-in operator's shop
    | access. It returns only the requested KPI, rule version, date, counts, coverage,
    | and update time. For O1, return the daily order count.
~~~

### Data Source & Implementation Assessment

~~~text
Measure  Daily active users
Rule  Count each signed-in customer who saved an item or placed an order at least once
    | during the UTC day.
Unit  accounts
Period  12 November 2026 UTC
Result status  Available
Check  Match
Approval  Pending
Source status  Traced
How to test  Expect 2 customers in E3. A repeated event, another action by the same
    | customer, and a stock update must leave the count at 2.
Next check  Only one day was reconciled. Missing customer keys or expired events can
    | prevent a complete count.
Evidence  E3's complete November 12 extract shows 2 active customers. The operator
    | reconciled it at 01:00 UTC on November 13.
Records and fields  The Cosmos DB CustomerActivity container stores immutable events
    | with shopId, customerKey, actorType, eventId, eventType, and occurredUtc.
Calculation  Select saved-item and placed-order events by shop, customer actor, and
    | UTC event day. Deduplicate event IDs. Count distinct customer keys across both
    | actions.
Read access  Proposed read-only dashboard API. Check the operator's shop access on
    | every request.
When to update  Process changes as they arrive. Aim for 10 minutes of lag. Compare
    | each day's total with the activity receipts after midnight.
Identifier  A1
Version  1
Category  Customer activity
Visibility  Shown
Page  Overview
Current setup  E3 contains immutable shopping actions in Cosmos DB. The operator
    | verified the day against the shop's activity receipts.
Source and fields  Read customer activity records in Azure Cosmos DB. Each record
    | identifies the shop, customer account, action, and time. Check who performed the
    | action.
Proposed changes  After approval, recount affected shop-days using distinct customer
    | keys. Include late actions by their original event day. Store the total without
    | customer keys.
Refresh schedule  Process changes as they arrive. Aim for 10 minutes of lag. Compare
    | each day's total with the activity receipts after midnight.
History to keep  Activity events expire after 30 days in this example. One day was
    | reconciled. The operator requests 365 days of daily distinct counts.
Past coverage  Recount retained events for complete days. Earlier dates need a
    | verified archive. Daily counts alone cannot produce distinct users across
    | several days.
Systems needed  Propose a scoped change-feed worker with checkpoint storage. Estimate
    | Cosmos DB request units and replay costs before approval.
Who maintains it  The activity operator would monitor partition lag, delayed events,
    | and missing customer keys. Retry from the last checkpoint and reconcile each
    | affected day.
How to check it  Replay a duplicate and a late event. Verify that two actions by one
    | customer still count once on their original UTC day.
Collection method  Consume the Cosmos DB change feed for immutable customer events.
    | Record progress per partition after saving affected days. Replay safely after an
    | interruption.
Result storage  Propose ShopKpiDaily in the existing SQL Server reporting database.
    | Replace one row per shop, KPI, rule version, and UTC day. Keep counts, coverage,
    | and update time.
Dashboard access  The shared reporting reader checks the signed-in operator's shop
    | access. It returns only the requested KPI, rule version, date, counts, coverage,
    | and update time. For A1, return the daily distinct customer count.
~~~

### Data Source & Implementation Assessment

~~~text
Measure  Files processed today
Rule  Count each supplier file version once on the UTC day of its first successful
    | import.
Unit  file version
Period  12 November 2026 UTC
Result status  Available
Check  Match
Approval  Pending
Source status  Traced
How to test  Expect 1 successful file version from 3 uploads in E4. A repeated notice
    | and a failed import leave the result at 1.
Next check  Only one day's success manifests were reconciled. An upload alone cannot
    | establish when processing finished.
Evidence  E4's complete November 12 manifest list confirms 1 processed file version.
    | Reconciliation finished at 00:30 UTC on November 13.
Records and fields  The import worker writes a success manifest to Azure Blob Storage
    | after committing the catalog update. It records shopId, versionKey, outcome, and
    | firstSuccessUtc.
Calculation  Select successful manifests for this shop. Use each unique source
    | version's first success time. Count it only on that UTC day.
Read access  Proposed read-only dashboard API. Check the operator's shop access on
    | every request.
When to update  Update when a completion notice arrives. Check for missed notices
    | nightly. Mark the result stale if the nightly reconciliation misses its
    | deadline.
Identifier  F1
Version  1
Category  Catalog imports
Visibility  Shown
Page  Overview
Current setup  E4 contains three uploads and one success manifest. The operator
    | currently reconciles worker receipts with the manifest list.
Source and fields  Read the worker's completion manifests in Azure Blob Storage. Each
    | names the shop, source version, outcome, and first successful completion time.
Proposed changes  After approval, deduplicate by shop and source version. Replace each
    | affected day's total after checking the first successful completion time.
Refresh schedule  Update when a completion notice arrives. Check for missed notices
    | nightly. Mark the result stale if the nightly reconciliation misses its
    | deadline.
History to keep  The shop keeps success manifests for 90 days. E4 covers one day. The
    | operator requests 365 days of daily processing counts.
Past coverage  Recount complete manifest days within retention. Recover older dates
    | only from equivalent worker receipts. A list of uploads cannot fill historical
    | gaps.
Systems needed  Propose a filtered Blob event subscription and access to read
    | completion manifests. Check listing costs, worker capacity, and permissions
    | before approval.
Who maintains it  The import operator would monitor delivery failures and the last
    | completed listing. Retry failed notices and reconcile missing receipts against
    | committed imports.
How to check it  Compare results with the import ledger. Repeat a successful notice,
    | leave one upload pending, and cross midnight on a later retry.
Collection method  Subscribe to new manifests under the completion prefix. Read the
    | manifest on each notice. Reconcile with a nightly listing to recover missed
    | notices.
Result storage  Propose ShopKpiDaily in the existing SQL Server reporting database.
    | Replace one row per shop, KPI, rule version, and UTC day. Keep counts, coverage,
    | and update time.
Dashboard access  The shared reporting reader checks the signed-in operator's shop
    | access. It returns only the requested KPI, rule version, date, counts, coverage,
    | and update time. For F1, return the daily successful import count.
~~~

## Save an offline copy

1. Select **Edit dashboard**.
2. Select **Edit** beside a number to change it. Clear its checkbox to hide it.
3. Select **Apply changes**.
4. Select **Save a copy**.
5. Open the download to see your edits.

The file shows fixed results. Ask the assistant to update it when you have new totals.

## Share a report or show live results

For a **private report**, name who can read each measure. Ask for a copy with only their permitted data. Protect that copy with sign-in and access checks.

To prepare a plan for **live results**, select **Set up live data**. Choose where to host the dashboard. Choose where each number comes from.

Select **Save setup plan**. Keep **KPI-setup.json** private. The download shows a message you can copy into your chat. After approval, check one refreshed total against your report before connecting the rest.

1. Confirm the rule version and update time for each measure.
2. List the server settings and read permissions for the chosen environment.
3. After you authorize the connection, verify the user's role and account on the server before each read.
4. Send only the permitted totals, their status, and the time of the last successful update.
5. Test with local records from 2 accounts.
6. Test the display for a failed read (**Unknown**) and a late update (**Late data**).

If the connection needs a secret, give the server access through a protected store such as Azure Key Vault. Keep the secret out of the browser, files, and chat.

**Before release**, test access and totals for the exact version and environment. Record how to restore the previous version. Get separate approval to publish, connect a source, or change a secret.
