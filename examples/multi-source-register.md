# Bracken Paper Shop · Suggested numbers to track

Private · Report version 1 · Owner approval pending

This example uses fictional records.

Start with **What we found**. Read the **Decision cards** to compare your choices. Use **Selected definitions** to check how each number is counted.

- **Application type** · Online stationery shop
- **What we found** · The operator needs four daily totals. Each comes from a different record. The shop has no shared history of these results.
- **Who and when** · One shop · November 12, 2026 · Coordinated Universal Time (UTC)
- **What we examined** · All records, results, and proposed systems in this example are fictional. Four extracts were checked. No live service was accessed.

**Continual KPI monitoring** · Ask your assistant to check for useful numbers each time you work together on a page. You can also say **Update my dashboard**. Open the dashboard page you want. Under **Add KPI → New suggestions**, select **Add** to place a widget. Your other widgets stay in place.

**Optional live dashboard** · Ask “Help me build a live dashboard using my current setup.” The AI assistant reviews the setup you allow it to see and suggests a private plan. You choose what to connect. Ask **Check my dashboard** to compare the refreshed numbers with your records.

## Task checks (4)

### H1 · Browse the storefront

- **User action** · A shopper opens the storefront. The gateway sends a final reply.
- **Saved record** · The five final statuses in E1 were 200, 503, 502, 200, and 503.
- **Report result** · The operator checks errors by searching the gateway log.
- **Current rule** · The operator wants the number of server errors and the 503 subset.
- **Our check** · ` At 12:01 UTC, the gateway counter confirmed five replies in the preceding minute. Three were server errors. Two of those were 503. `
- **Still unknown** · The sample cannot show a full day's errors or identify the cause.
- **Next step** · Compare daily export coverage with the gateway's independent request counter.

### O1 · Place an order

- **User action** · A shopper submits an order. The service saves its header before recording payment.
- **Saved record** · E2 has three November 12 order headers. A fourth header belongs to an order created November 11 and paid November 12.
- **Report result** · The operator can look up orders in the ledger. It has no daily trend.
- **Current rule** · Count customer orders by original creation time.
- **Our check** · ` The full November 12 ledger confirmed 3 new orders at 00:10 UTC on November 13. `
- **Still unknown** · The evidence covers one UTC day.
- **Next step** · Check how deleted orders affect earlier dates.

### A1 · Save a product

- **User action** · A signed-in shopper saves a product or places an order.
- **Saved record** · E3 covers two customers. One saved and ordered. The other saved twice. A staff stock update was also recorded.
- **Report result** · The operator can inspect activity receipts. The shop has no daily active-user trend.
- **Current rule** · Count distinct customers who saved an item or placed an order.
- **Our check** · ` The complete November 12 activity extract matched the receipts at 01:00 UTC on November 13. It contains 2 active customers. `
- **Still unknown** · Guest activity cannot be linked to a signed-in customer.
- **Next step** · Check each partition and the handling of late events before publishing other days.

### F1 · Import a supplier file

- **User action** · A supplier uploads a catalog file. A worker validates its contents and applies the changes.
- **Saved record** · E4 has three uploads. One version succeeded, one failed, and one remained queued. The successful version produced one completion manifest.
- **Report result** · The operator sees uploads in storage and checks the worker ledger for completed imports.
- **Current rule** · Count each source file version on its first successful processing day.
- **Our check** · ` The full November 12 manifest listing matched the worker ledger at 00:30 UTC on November 13. One version succeeded. `
- **Still unknown** · The receipts establish completion for one day.
- **Next step** · Check receipt retention and use a scheduled listing to recover missing notices.

## User journey (4)

### H1 · Open a product page

- **People and records** · A shopper and the storefront gateway.
- **User goal** · View an available product.
- **Start** · The gateway receives a product request.
- **Usable outcome** · The shopper can use the product page.
- **Project evidence** · E1 shows final gateway replies. It cannot show what appeared on the shopper's screen.

### O1 · Submit an order

- **People and records** · A shopper and the order service.
- **User goal** · Receive confirmation that the shop created an order.
- **Start** · The shopper submits the basket.
- **Usable outcome** · The service commits an order header and returns the order confirmation.
- **Project evidence** · E2 verifies creation times. The shopper's confirmation screen was unavailable.

### A1 · Use shopping tools

- **People and records** · A signed-in shopper and the activity service.
- **User goal** · Save an item or place an order.
- **Start** · The shopper chooses a product action.
- **Usable outcome** · The service records the completed action for that customer.
- **Project evidence** · E3 separates customer actions from staff work. It supplies one full day of activity.

### F1 · Update the supplier catalog

- **People and records** · A supplier, import worker, and catalog operator.
- **User goal** · Make a new supplier catalog available to the store.
- **Start** · The supplier uploads a versioned catalog file.
- **Usable outcome** · The worker commits the import and records its success.
- **Project evidence** · E4 distinguishes the successful import from a failed import and a queued upload.

## Research source (4)

### IETF · HTTP server errors

- **Public source** · <https://www.rfc-editor.org/rfc/rfc9110.html#section-15.6>
- **Date checked** · 2026-12-07
- **Why it fits** · Count final replies at the gateway. Keep 503 as one part of the 5xx total.
- **Source definition** · The 5xx family covers server errors. A 503 reports temporary inability to handle a request.
- **Related KPI IDs** · H1

### Microsoft · Counting distinct SQL values

- **Public source** · <https://learn.microsoft.com/en-us/sql/t-sql/functions/count-transact-sql>
- **Date checked** · 2026-12-07
- **Why it fits** · Apply the count to eligible order identifiers after filtering by shop and creation time.
- **Source definition** · COUNT DISTINCT counts the unique non-null values of an expression.
- **Related KPI IDs** · O1

### Microsoft · Azure Cosmos DB change feed

- **Public source** · <https://learn.microsoft.com/en-us/azure/cosmos-db/change-feed>
- **Date checked** · 2026-12-07
- **Why it fits** · Use it to find new immutable activity events. The business rule still determines which actions qualify.
- **Source definition** · The change feed lets a consumer process container changes incrementally.
- **Related KPI IDs** · A1

### Microsoft · Azure Blob Storage events

- **Public source** · <https://learn.microsoft.com/en-us/azure/storage/blobs/storage-blob-event-overview>
- **Date checked** · 2026-12-07
- **Why it fits** · Subscribe to new completion manifests. A new supplier upload only starts the import journey.
- **Source definition** · Storage events can notify subscribers when a blob is created or deleted.
- **Related KPI IDs** · F1

## Coverage audit (4)

### HTTP server errors today

- **KPI ID** · H1
- **Coverage status** · Data missing
- **Priority** · Core
- **Current rule** · The operator wants the number of server errors and the 503 subset.
- **Fields and access** · E1. The restricted gateway export records shop, request key, finish time, traffic class, and final HTTP status.
- **Coverage and checks** · ` E1 covers 12:00 to 12:01 UTC on November 12. It confirms 3 errors among 5 replies, including 2 with status 503. The daily count is unknown. `
- **Measurement gaps** · E1 covers one minute. Verify unsampled daily exports against the gateway counter.
- **Reason for choice** · Decide when to investigate failures at the storefront gateway.
- **Business question** · How many storefront requests ended in a server error?
- **Qualifying outcome** · The storefront gateway ends a request with a 5xx reply.
- **What could mislead** · An application exception may end in 200. One error can appear in both application and gateway logs.
- **Review status** · Selected
- **Decision ID** · dc01
- **Rule version** · 1

### Orders created today

- **KPI ID** · O1
- **Coverage status** · Can calculate
- **Priority** · Core
- **Current rule** · Count customer orders by original creation time.
- **Fields and access** · E2. Read the shop's SQL Server Orders table through an approved reporting view. Use shopId, orderId, createdUtc, and isTest.
- **Coverage and checks** · ` E2's complete November 12 header list contains 3 new orders. The operator checked it at 00:10 UTC on November 13. `
- **Measurement gaps** · Only November 12 was checked. Verify older creation times and deleted-order history before expanding the range.
- **Reason for choice** · Decide whether the packing team needs another shift.
- **Business question** · How many new orders entered the packing queue today?
- **Qualifying outcome** · The shop first commits the order header.
- **What could mislead** · Counting payments, updates, or order lines can assign the order to the wrong day or count it twice.
- **Review status** · Selected
- **Decision ID** · dc02
- **Rule version** · 1

### Daily active users

- **KPI ID** · A1
- **Coverage status** · Can calculate
- **Priority** · Core
- **Current rule** · Count distinct customers who saved an item or placed an order.
- **Fields and access** · E3. The Cosmos DB CustomerActivity container stores immutable events with shopId, customerKey, actorType, eventId, eventType, and occurredUtc.
- **Coverage and checks** · ` E3's complete November 12 extract shows 2 active customers. The operator reconciled it at 01:00 UTC on November 13. `
- **Measurement gaps** · Only one day was reconciled. Missing customer keys or expired events can prevent a complete count.
- **Reason for choice** · Check whether signed-in customers are using the shop's shopping tools.
- **Business question** · How many signed-in customers used the shop's shopping tools today?
- **Qualifying outcome** · A customer completes a saved-item or placed-order action.
- **What could mislead** · Counting every changed document would include stock updates and duplicate customer actions.
- **Review status** · Selected
- **Decision ID** · dc03
- **Rule version** · 1

### Files processed today

- **KPI ID** · F1
- **Coverage status** · Can calculate
- **Priority** · Core
- **Current rule** · Count each source file version on its first successful processing day.
- **Fields and access** · E4. The import worker writes a success manifest to Azure Blob Storage after committing the catalog update. It records shopId, versionKey, outcome, and firstSuccessUtc.
- **Coverage and checks** · ` E4's complete November 12 manifest list confirms 1 processed file version. Reconciliation finished at 00:30 UTC on November 13. `
- **Measurement gaps** · Only one day's success manifests were reconciled. An upload alone cannot establish when processing finished.
- **Reason for choice** · Decide whether the operator needs to investigate a catalog import backlog.
- **Business question** · How many supplier files finished processing today?
- **Qualifying outcome** · The worker records the source version's first successful import.
- **What could mislead** · Upload counts include failed and queued files. Duplicate delivery can count one completion several times.
- **Review status** · Selected
- **Decision ID** · dc04
- **Rule version** · 1

## What the evidence shows (1)

### One day at the paper shop

- **Counts and periods** · November 12 had 3 newly created orders, 2 active customers, and 1 completed file version. Only one minute of gateway replies was checked.
- **Observation** · E2, E3, and E4 each cover the full day. E1 shows 3 gateway errors in the checked minute.
- **Interpretation** · The daily order and customer totals use different units. Their difference cannot establish a failed checkout.
- **Breakdown** · Counts cover one shop. No region or supplier breakdown was verified.
- **Decision** · Plan packing from the order count. Use the worker's ledger to investigate queued imports.
- **Limits** · No earlier day was reconciled. The checked gateway minute cannot establish a daily total.

## Page map (4)

### H1 · HTTP server errors today

- **Where it starts** · Public storefront gateway.
- **Where results appear** · Store operations · Service reliability.
- **Who can see it** · Operators authorized for this shop.
- **KPI IDs** · H1 (rule 1)
- **Draft change** · Draft only. Use the shared reporting reader to show H1 for this operator's shop after approval.

### O1 · Orders created today

- **Where it starts** · Checkout and the order service.
- **Where results appear** · Store operations · Orders.
- **Who can see it** · Operators authorized for this shop.
- **KPI IDs** · O1 (rule 1)
- **Draft change** · Draft only. Use the shared reporting reader to show O1 for this operator's shop after approval.

### A1 · Daily active users

- **Where it starts** · Saved items, checkout, and the activity service.
- **Where results appear** · Store operations · Customer activity.
- **Who can see it** · Operators authorized for this shop.
- **KPI IDs** · A1 (rule 1)
- **Draft change** · Draft only. Use the shared reporting reader to show A1 for this operator's shop after approval.

### F1 · Files processed today

- **Where it starts** · Supplier uploads and the catalog import worker.
- **Where results appear** · Store operations · Catalog imports.
- **Who can see it** · Operators authorized for this shop.
- **KPI IDs** · F1 (rule 1)
- **Draft change** · Draft only. Use the shared reporting reader to show F1 for this operator's shop after approval.

## Journey measurement (0)

## Decision cards (4)

### dc01 · HTTP server errors today

- **KPI ID** · H1
- **Rule version** · 1
- **Existing coverage** · Data missing
- **Why it matters** · Start here because errors can stop shoppers from seeing products. Use the count to decide when to investigate.
- **What to track** · Count distinct storefront requests whose final gateway reply had status 500 through 599. Show the 503 count as a subset.
- **Fictional example** · Replies of 200, 503, 502, 200, and 503 give 3 server errors. Two were 503.
- **Possible filters** · Select a UTC day for this shop.
- **Optional detail** · Compare routes if each route has enough complete records.
- **Proposed readers** · The shop's authorized operators.
- **Possible source** · The gateway records the final reply it sends to each request.
- **Known gaps** · E1 covers one minute. Verify unsampled daily exports against the gateway counter.
- **Owner choice** · Yes

### dc02 · Orders created today

- **KPI ID** · O1
- **Rule version** · 1
- **Existing coverage** · Can calculate
- **Why it matters** · Use new orders to plan packing capacity, including orders that are still awaiting payment.
- **What to track** · Count distinct customer orders first created for this shop on the UTC day. Use the original creation time regardless of payment time.
- **Fictional example** · Three new orders plus an older order paid today still give 3 orders created today.
- **Possible filters** · Select a UTC day for this shop.
- **Optional detail** · Compare fulfillment routes when every eligible order has a reliable route.
- **Proposed readers** · The shop's authorized operators.
- **Possible source** · SQL Server stores one header per order with its original creation time.
- **Known gaps** · Only November 12 was checked. Verify older creation times and deleted-order history before expanding the range.
- **Owner choice** · Yes

### dc03 · Daily active users

- **KPI ID** · A1
- **Rule version** · 1
- **Existing coverage** · Can calculate
- **Why it matters** · Daily active customers help the operator decide whether a drop in use needs investigation.
- **What to track** · Count each signed-in customer who saved an item or placed an order at least once during the UTC day.
- **Fictional example** · One customer saved and ordered. Another saved a product twice. Both together give 2 active users.
- **Possible filters** · Select a UTC day for this shop.
- **Optional detail** · Compare the two shopping actions while counting shared customers only once in the combined total.
- **Proposed readers** · The shop's authorized operators.
- **Possible source** · The activity record names the customer action and when it happened. Staff and background work have separate actor types.
- **Known gaps** · Only one day was reconciled. Missing customer keys or expired events can prevent a complete count.
- **Owner choice** · Yes

### dc04 · Files processed today

- **KPI ID** · F1
- **Rule version** · 1
- **Existing coverage** · Can calculate
- **Why it matters** · Use successful imports to decide whether the catalog operator should investigate a backlog.
- **What to track** · Count each supplier file version once on the UTC day of its first successful import.
- **Fictional example** · Three files arrived. One finished, one failed, and one waited. The daily processed count is 1.
- **Possible filters** · Select a UTC day for this shop.
- **Optional detail** · Compare arrivals and completions by supplier if both records include a reliable supplier key.
- **Proposed readers** · The shop's authorized operators.
- **Possible source** · A completion manifest is the worker's receipt for a successfully imported supplier file version.
- **Known gaps** · Only one day's success manifests were reconciled. An upload alone cannot establish when processing finished.
- **Owner choice** · Yes

## Selected definitions (4)

### Service reliability

#### dc01 · H1 · HTTP server errors today

- **Rule version** · 1
- **Counting rule** · Count distinct storefront requests whose final gateway reply had status 500 through 599. Show the 503 count as a subset.
- **Purpose** · Decide when to investigate failures at the storefront gateway.
- **Category** · Service reliability
- **Eligible population** · Final public storefront replies for this shop.
- **Period** · A UTC calendar day. Mark today provisional until the day closes and the checks finish.
- **What to exclude** · Exclude probes, other shops, and requests without a final reply.
- **Time zone** · UTC, chosen by the fictional operator.
- **Selected filters** · Choose one day or view daily totals across an available date range.
- **Who can see it** · Operators authorized to view this shop.
- **Display page** · Proposed private dashboard. Store operations · Service reliability.
- **Source** · The gateway records the final reply it sends to each request.
- **Fictional example** · Replies of 200, 503, 502, 200, and 503 give 3 server errors. Two were 503.
- **Measurement gaps** · E1 covers one minute. Verify unsampled daily exports against the gateway counter.

##### Data Source & Implementation Assessment

- **Existing coverage** · Data missing
- **Current tracking** · ` E1 covers 12:00 to 12:01 UTC on November 12. It confirms 3 errors among 5 replies, including 2 with status 503. The daily count is unknown. `
- **Source fields and access** · The restricted gateway export records shop, request key, finish time, traffic class, and final HTTP status.
- **Detailed calculation** · Group final replies by shop and request key. Count 500 through 599, count the 503 subset, and retain all eligible replies as context.
- **Proposed steps** · After approval, read each completed gateway export. Deduplicate requests, count both error groups, and replace the daily result.
- **Acceptance test** · Expect 3 errors among 5 replies in E1, including 2 with status 503. A duplicate export must leave all three counts unchanged.

**Source and collection**

- **Source and fields** · Use the gateway's restricted final-response export. Select the shop, request key, completion time, traffic class, and final status.
- **Current setup** · E1 contains the five final replies for a controlled minute. The operator currently searches the gateway log by hand.
- **Collection method** · Read completed export files in order every 5 minutes. Resume at the last checked file. Deduplicate overlapping exports by request key.

**Changes and dashboard access**

- **Proposed changes** · After approval, group replies by UTC day. Save errors, the 503 subset, the eligible total, and the latest complete time.
- **Systems needed** · Propose reusing the shop's export reader. Check access, transfer charges, and database capacity before approval.
- **Result storage** · Propose ShopKpiDaily in the existing SQL Server reporting database. Replace one row per shop, KPI, rule version, and UTC day. Keep counts, coverage, and update time.
- **Dashboard access** · The shared reporting reader checks the signed-in operator's shop access. It returns only the requested KPI, rule version, date, counts, coverage, and update time. For H1, return the daily 5xx errors, the 503 subset, and eligible replies.

**Updates and history**

- **Refresh schedule** · Check every 5 minutes. Mark an open day provisional and flag the feed stale after 15 minutes without a checked export.
- **History to keep** · The fictional gateway setting retains raw exports for 7 days. The operator requests 365 days of checked daily counts.
- **Past coverage** · Reconcile available exports with the gateway counter. Older days need a verified archive. Leave unsupported dates unknown.

**Checks and maintenance**

- **How to check it** · Replay the same export twice. Verify 3 errors, including 2 with status 503, among 5 eligible final replies.
- **Who maintains it** · The service operator would retry a missing file before expiry. Mark the day incomplete when the export and gateway totals disagree.

**Draft implementation prompt**

> Attach multi-source-register.md for Bracken Paper Shop, report version 1. Use dc01 · H1 · HTTP server errors today · Rule version 1. Attach the Phase 1 approval recorded in STATUS.md or its project equivalent. Attach the Phase 2 decision that permits this local change for this rule and scope. If an attachment or permission is missing, ask for it before editing.
>
> Use the selected calculation, source, time zone, and exclusions in that entry. Population: Final public storefront replies for this shop. Audience: Operators authorized to view this shop. Display: Proposed private dashboard. Store operations · Service reliability.
>
> Change: After approval, read each completed gateway export. Deduplicate requests, count both error groups, and replace the daily result. Test: Expect 3 errors among 5 replies in E1, including 2 with status 503. A duplicate export must leave all three counts unchanged. Use the Data Source & Implementation Assessment section of this entry for the source, refresh schedule, history, and checks. Confirm coverage before reporting values for earlier dates.

### Sales operations

#### dc02 · O1 · Orders created today

- **Rule version** · 1
- **Counting rule** · Count distinct customer orders first created for this shop on the UTC day. Use the original creation time regardless of payment time.
- **Purpose** · Decide whether the packing team needs another shift.
- **Category** · Sales operations
- **Eligible population** · Production customer order headers for this shop.
- **Period** · A UTC calendar day. Mark today provisional until the day closes and the checks finish.
- **What to exclude** · Exclude test orders, other shops, and orders created on another day.
- **Time zone** · UTC, chosen by the fictional operator.
- **Selected filters** · Choose one day or view daily totals across an available date range.
- **Who can see it** · Operators authorized to view this shop.
- **Display page** · Proposed private dashboard. Store operations · Orders.
- **Source** · SQL Server stores one header per order with its original creation time.
- **Fictional example** · Three new orders plus an older order paid today still give 3 orders created today.
- **Measurement gaps** · Only November 12 was checked. Verify older creation times and deleted-order history before expanding the range.

##### Data Source & Implementation Assessment

- **Existing coverage** · Can calculate
- **Current tracking** · ` E2's complete November 12 header list contains 3 new orders. The operator checked it at 00:10 UTC on November 13. `
- **Source fields and access** · Read the shop's SQL Server Orders table through an approved reporting view. Use shopId, orderId, createdUtc, and isTest.
- **Detailed calculation** · Filter by shop and production orders with createdUtc at or after midnight and before the next midnight. Count distinct nonempty order IDs.
- **Proposed steps** · After approval, run a read-only count on the order headers. Replace the shop's daily summary and reconcile it with the order ledger.
- **Acceptance test** · Expect 3 November 12 orders. Exclude a November 11 order paid November 12. Extra order lines and later payment updates leave the count at 3.

**Source and collection**

- **Source and fields** · Read the shop's order records in SQL Server. Each record gives the order number, the original creation time, and whether it was a test order.
- **Current setup** · The operator can count headers in the order ledger. E2 confirms 3 creations for the full UTC day.
- **Collection method** · Query the read-only SQL Server reporting view every 15 minutes. Count distinct order IDs inside the shop and UTC date bounds.

**Changes and dashboard access**

- **Proposed changes** · After approval, replace the current day's count after each query. Recount recently corrected dates before publishing a final value.
- **Systems needed** · Reuse the existing SQL reporting database and scheduler if capacity permits. Check query load and read-only permissions before approval.
- **Result storage** · Propose ShopKpiDaily in the existing SQL Server reporting database. Replace one row per shop, KPI, rule version, and UTC day. Keep counts, coverage, and update time.
- **Dashboard access** · The shared reporting reader checks the signed-in operator's shop access. It returns only the requested KPI, rule version, date, counts, coverage, and update time. For O1, return the daily order count.

**Updates and history**

- **Refresh schedule** · Propose a 15-minute refresh and a closing check after midnight. Show stale after 45 minutes without a successful read.
- **History to keep** · E2 covers one full day. Older header retention is unknown. The operator requests 365 days of checked totals.
- **Past coverage** · Query older headers only for days with complete creation and deletion history. Confirm totals against the daily order ledger.

**Checks and maintenance**

- **How to check it** · Compare the daily count with the full order ledger. Test an older paid order, a repeat line, and the next day's midnight boundary.
- **Who maintains it** · The sales operator would retry failed counts and record the latest complete day. Never replace a checked count with a failed query.

**Draft implementation prompt**

> Attach multi-source-register.md for Bracken Paper Shop, report version 1. Use dc02 · O1 · Orders created today · Rule version 1. Attach the Phase 1 approval recorded in STATUS.md or its project equivalent. Attach the Phase 2 decision that permits this local change for this rule and scope. If an attachment or permission is missing, ask for it before editing.
>
> Use the selected calculation, source, time zone, and exclusions in that entry. Population: Production customer order headers for this shop. Audience: Operators authorized to view this shop. Display: Proposed private dashboard. Store operations · Orders.
>
> Change: After approval, run a read-only count on the order headers. Replace the shop's daily summary and reconcile it with the order ledger. Test: Expect 3 November 12 orders. Exclude a November 11 order paid November 12. Extra order lines and later payment updates leave the count at 3. Use the Data Source & Implementation Assessment section of this entry for the source, refresh schedule, history, and checks. Confirm coverage before reporting values for earlier dates.

### Customer activity

#### dc03 · A1 · Daily active users

- **Rule version** · 1
- **Counting rule** · Count each signed-in customer who saved an item or placed an order at least once during the UTC day.
- **Purpose** · Check whether signed-in customers are using the shop's shopping tools.
- **Category** · Customer activity
- **Eligible population** · Signed-in customers of this shop with a qualifying action.
- **Period** · A UTC calendar day. Mark today provisional until the day closes and the checks finish.
- **What to exclude** · Exclude guests, staff, background writes, registrations alone, and events without a qualifying action.
- **Time zone** · UTC, chosen by the fictional operator.
- **Selected filters** · Choose one day or view daily totals across an available date range.
- **Who can see it** · Operators authorized to view this shop.
- **Display page** · Proposed private dashboard. Store operations · Customer activity.
- **Source** · The activity record names the customer action and when it happened. Staff and background work have separate actor types.
- **Fictional example** · One customer saved and ordered. Another saved a product twice. Both together give 2 active users.
- **Measurement gaps** · Only one day was reconciled. Missing customer keys or expired events can prevent a complete count.

##### Data Source & Implementation Assessment

- **Existing coverage** · Can calculate
- **Current tracking** · ` E3's complete November 12 extract shows 2 active customers. The operator reconciled it at 01:00 UTC on November 13. `
- **Source fields and access** · The Cosmos DB CustomerActivity container stores immutable events with shopId, customerKey, actorType, eventId, eventType, and occurredUtc.
- **Detailed calculation** · Select saved-item and placed-order events by shop, customer actor, and UTC event day. Deduplicate event IDs. Count distinct customer keys across both actions.
- **Proposed steps** · After approval, watch the customer activity feed. Recount affected days from eligible events and save only the distinct daily total.
- **Acceptance test** · Expect 2 customers in E3. A repeated event, another action by the same customer, and a stock update must leave the count at 2.

**Source and collection**

- **Source and fields** · Read customer activity records in Azure Cosmos DB. Each record identifies the shop, customer account, action, and time. Check who performed the action.
- **Current setup** · E3 contains immutable shopping actions in Cosmos DB. The operator verified the day against the shop's activity receipts.
- **Collection method** · Consume the Cosmos DB change feed for immutable customer events. Record progress per partition after saving affected days. Replay safely after an interruption.

**Changes and dashboard access**

- **Proposed changes** · After approval, recount affected shop-days using distinct customer keys. Include late actions by their original event day. Store the total without customer keys.
- **Systems needed** · Propose a scoped change-feed worker with checkpoint storage. Estimate Cosmos DB request units and replay costs before approval.
- **Result storage** · Propose ShopKpiDaily in the existing SQL Server reporting database. Replace one row per shop, KPI, rule version, and UTC day. Keep counts, coverage, and update time.
- **Dashboard access** · The shared reporting reader checks the signed-in operator's shop access. It returns only the requested KPI, rule version, date, counts, coverage, and update time. For A1, return the daily distinct customer count.

**Updates and history**

- **Refresh schedule** · Process changes as they arrive. Aim for 10 minutes of lag. Compare each day's total with the activity receipts after midnight.
- **History to keep** · Activity events expire after 30 days in this example. One day was reconciled. The operator requests 365 days of daily distinct counts.
- **Past coverage** · Recount retained events for complete days. Earlier dates need a verified archive. Daily counts alone cannot produce distinct users across several days.

**Checks and maintenance**

- **How to check it** · Replay a duplicate and a late event. Verify that two actions by one customer still count once on their original UTC day.
- **Who maintains it** · The activity operator would monitor partition lag, delayed events, and missing customer keys. Retry from the last checkpoint and reconcile each affected day.

**Draft implementation prompt**

> Attach multi-source-register.md for Bracken Paper Shop, report version 1. Use dc03 · A1 · Daily active users · Rule version 1. Attach the Phase 1 approval recorded in STATUS.md or its project equivalent. Attach the Phase 2 decision that permits this local change for this rule and scope. If an attachment or permission is missing, ask for it before editing.
>
> Use the selected calculation, source, time zone, and exclusions in that entry. Population: Signed-in customers of this shop with a qualifying action. Audience: Operators authorized to view this shop. Display: Proposed private dashboard. Store operations · Customer activity.
>
> Change: After approval, watch the customer activity feed. Recount affected days from eligible events and save only the distinct daily total. Test: Expect 2 customers in E3. A repeated event, another action by the same customer, and a stock update must leave the count at 2. Use the Data Source & Implementation Assessment section of this entry for the source, refresh schedule, history, and checks. Confirm coverage before reporting values for earlier dates.

### Catalog imports

#### dc04 · F1 · Files processed today

- **Rule version** · 1
- **Counting rule** · Count each supplier file version once on the UTC day of its first successful import.
- **Purpose** · Decide whether the operator needs to investigate a catalog import backlog.
- **Category** · Catalog imports
- **Eligible population** · Supplier catalog file versions for this shop.
- **Period** · A UTC calendar day. Mark today provisional until the day closes and the checks finish.
- **What to exclude** · Exclude uploads still waiting, failed imports, duplicate notices, and later retries of the same successful version.
- **Time zone** · UTC, chosen by the fictional operator.
- **Selected filters** · Choose one day or view daily totals across an available date range.
- **Who can see it** · Operators authorized to view this shop.
- **Display page** · Proposed private dashboard. Store operations · Catalog imports.
- **Source** · A completion manifest is the worker's receipt for a successfully imported supplier file version.
- **Fictional example** · Three files arrived. One finished, one failed, and one waited. The daily processed count is 1.
- **Measurement gaps** · Only one day's success manifests were reconciled. An upload alone cannot establish when processing finished.

##### Data Source & Implementation Assessment

- **Existing coverage** · Can calculate
- **Current tracking** · ` E4's complete November 12 manifest list confirms 1 processed file version. Reconciliation finished at 00:30 UTC on November 13. `
- **Source fields and access** · The import worker writes a success manifest to Azure Blob Storage after committing the catalog update. It records shopId, versionKey, outcome, and firstSuccessUtc.
- **Detailed calculation** · Select successful manifests for this shop. Use each unique source version's first success time. Count it only on that UTC day.
- **Proposed steps** · After approval, consume notices for completion manifests, read the receipts, and replace the daily count. Recheck the manifest listing for missed notices.
- **Acceptance test** · Expect 1 successful file version from 3 uploads in E4. A repeated notice and a failed import leave the result at 1.

**Source and collection**

- **Source and fields** · Read the worker's completion manifests in Azure Blob Storage. Each names the shop, source version, outcome, and first successful completion time.
- **Current setup** · E4 contains three uploads and one success manifest. The operator currently reconciles worker receipts with the manifest list.
- **Collection method** · Subscribe to new manifests under the completion prefix. Read the manifest on each notice. Reconcile with a nightly listing to recover missed notices.

**Changes and dashboard access**

- **Proposed changes** · After approval, deduplicate by shop and source version. Replace each affected day's total after checking the first successful completion time.
- **Systems needed** · Propose a filtered Blob event subscription and access to read completion manifests. Check listing costs, worker capacity, and permissions before approval.
- **Result storage** · Propose ShopKpiDaily in the existing SQL Server reporting database. Replace one row per shop, KPI, rule version, and UTC day. Keep counts, coverage, and update time.
- **Dashboard access** · The shared reporting reader checks the signed-in operator's shop access. It returns only the requested KPI, rule version, date, counts, coverage, and update time. For F1, return the daily successful import count.

**Updates and history**

- **Refresh schedule** · Update when a completion notice arrives. Check for missed notices nightly. Mark the result stale if the nightly reconciliation misses its deadline.
- **History to keep** · The shop keeps success manifests for 90 days. E4 covers one day. The operator requests 365 days of daily processing counts.
- **Past coverage** · Recount complete manifest days within retention. Recover older dates only from equivalent worker receipts. A list of uploads cannot fill historical gaps.

**Checks and maintenance**

- **How to check it** · Compare results with the import ledger. Repeat a successful notice, leave one upload pending, and cross midnight on a later retry.
- **Who maintains it** · The import operator would monitor delivery failures and the last completed listing. Retry failed notices and reconcile missing receipts against committed imports.

**Draft implementation prompt**

> Attach multi-source-register.md for Bracken Paper Shop, report version 1. Use dc04 · F1 · Files processed today · Rule version 1. Attach the Phase 1 approval recorded in STATUS.md or its project equivalent. Attach the Phase 2 decision that permits this local change for this rule and scope. If an attachment or permission is missing, ask for it before editing.
>
> Use the selected calculation, source, time zone, and exclusions in that entry. Population: Supplier catalog file versions for this shop. Audience: Operators authorized to view this shop. Display: Proposed private dashboard. Store operations · Catalog imports.
>
> Change: After approval, consume notices for completion manifests, read the receipts, and replace the daily count. Recheck the manifest listing for missed notices. Test: Expect 1 successful file version from 3 uploads in E4. A repeated notice and a failed import leave the result at 1. Use the Data Source & Implementation Assessment section of this entry for the source, refresh schedule, history, and checks. Confirm coverage before reporting values for earlier dates.

## Excluded recommendations (0)

Phase 1 stays open. Ask the owner to approve the PDF and register for report version 1. Get separate permission for app changes, commits, pushes, or deployment.
