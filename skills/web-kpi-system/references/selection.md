# Select key performance indicators (KPIs)

In Phase 1, start with the work people do. Discover candidates from user journeys, general app health, research, and project evidence. An existing dashboard is one source of evidence.

## Identify the task type

1. Use the owner's description and permitted project evidence. Ask **What do people use your app to do?** only if it remains unclear.
2. Identify who uses the app, who operates it, and the decisions each role can make.
3. Map the important record types and their relationships. For example, a household can have several accounts, properties, and inventory items.
4. For each main journey, name the user, goal, start, and evidence of a usable result. Trace the action to that result.
5. Mark each task type as **Confirmed**, **Inferred**, or **Unknown**. Ask only about gaps that affect discovery.
6. [Research suitable measures](#research-suitable-measures). Check [general app health](#general-website-and-app-health) and the outcomes for each supported task type.

Use owner statements, task screens, source code, saved records, and report definitions. A name, a price field, or a payment button alone cannot establish the application type.

If the owner or direct evidence identifies the task, use **Confirmed**. If only indirect evidence supports it, use **Inferred**. Otherwise, use **Unknown**.

| Evidence | Starting list |
| --- | --- |
| Customers order products online | Online store |
| People record their belongings by household | Household inventory |
| People request, book, perform, or resolve work | Service |
| Customers pay subscription fees or advertisers pay for ad space | Paid subscriptions and advertising |
| The project supports several of these tasks | Use the applicable lists by task. Keep shared definitions in 1 entry. |
| The evidence supports another task or leaves the outcome unclear | Research that task. Ask about its intended outcome if it remains unclear. |

For example, a business can sell parts and book repairs. A paid order cannot confirm a completed repair. If the business only invoices repairs, skip retail checkout measures.

If the owner has no specific decision yet, suggest one from the main task. Consider useful breakdowns during discovery. Offer page-level detail when it supports a decision. Use the [starter sets](starter.md) unless the owner wants individual review.

## Compare expected measures with current KPIs

Keep a private record of every candidate, including ones that need new data.

1. Write the business question and the decision the reader could make. Name the category, journey, counting unit, and confirmed outcome. Link research and project evidence separately.
2. Search the permitted sources for the current rule and alternate labels. Check screens, code, saved records, reports, and fields.
3. Trace the source, keys, timestamps, filters, and access limits. Check when collection began, which clients it covers, and how long records last.
4. Compare the current and proposed rules for the same population and period. Record whether the source confirms a durable outcome.
5. Record a coverage result below. Name one condition that could mislead the reader, its likely effect, and the next check. Record verification separately.

| Comparison result | Evidence |
| --- | --- |
| Existing | The project uses the same rule. Link the entry, even if its label differs. |
| Different rule | The same label or intended outcome has a different counting rule. Preserve both definitions. |
| Can calculate | The permitted data supports the rule for this scope and period. The examined sources contain no matching calculation. |
| Data missing | A known gap prevents calculation. Name the missing fields or links. |
| Unknown | The review cannot establish the rule, coverage, or data availability. State the next check. |
| Does not apply | The task or decision excludes this measure. Give the reason. |

Give a result for each related report. For example, a rule can match the mobile report and differ from the website report.

State separately whether the data supports the calculation. With partial evidence, use **not found in the sources checked** for a missing match. Identify the sources and limits. Use **Can calculate** when available records support the rule. Use **Unknown** when their coverage is unclear.

Keep verification and approval separate from this comparison.

Recommend a small core set that answers the owner's main questions. Keep useful breakdowns and diagnostic measures as optional support. A core measure can have **Data missing**. Explain what the owner could decide once it can be measured.

Start with the decision the owner faces next. For a household inventory app, improving setup calls for a count of new households that saved their first item. Improving exports calls for the share of eligible requests that produced a readable file. Both fit the same app. Choose the first card using the owner's goal. If you infer that goal, state the assumption so the owner can correct it.

Check how often people need the task. A household may update its inventory after a purchase. A quiet month alone cannot explain why the household did not return. [NAIC guidance on maintaining a home inventory](https://content.naic.org/article/what-you-need-know-when-filing-homeowners-claim)

Record each important omission and its reason. Distinguish an owner decline from a candidate outside scope or a diagnostic detail. If the owner gives no reason for a decline, record **Reason not given**. Preserve existing KPIs even when a different rule is recommended.

For individual review, use the [Phase 1 interview](phase-1.md) for each recommendation. Write a [register entry](register.md#describe-each-recommendation) for each completed definition.

## General website and app health

Check each group of measures against the work people do in this app. First define what you will count. A person may have several accounts, and several people can share a household.

One account can start several sessions and produce many events.

| Owner question | Candidate measures and evidence to check |
| --- | --- |
| How do visitors find us? | Count observed visitors under the permitted identity rule. Separate first acquisition source from the source of each session. Keep missing attribution visible. |
| How many new accounts were created? | Separate registration attempts from confirmed account creation. Count distinct account IDs by creation time. State how guest, test, and merged accounts qualify. |
| Can people sign in? | Count confirmed interactive sign-ins and distinct accounts signing in. Count failed attempts separately. Exclude silent authentication, token refreshes, and duplicate events from successful logins. |
| Are people using the app again? | Compare active and inactive accounts using a [qualifying action](#active-and-inactive-users). For returning visitors, verify a prior visit under the same identity rule. |
| Do new accounts continue using it? | Group accounts by start period. Define a later return window and meaningful action. Divide qualifying returning accounts by eligible accounts with complete follow-up. |
| Are we gaining or losing accounts? | Count existing accounts at each cutoff, accounts created during the period, and accounts with a completed deletion. Report deletion requests separately. |
| Which important tasks fail? | Count eligible attempts and their outcomes for each journey. Link failures to the affected task. Show errors, timeouts, cancellations, and unfinished attempts separately. |
| Can we rely on this result? | Check the share of eligible records with missing or conflicting evidence. Report the denominator and which decision the gap affects. |

For example, 3 interactive logins from 1 account and 4 token refreshes give 3 logins and 1 account signing in. This fictional example assumes complete records and distinct login attempts. A failed sign-in can have no confirmed account identity.

Verify how the actual sign-in service identifies a successful customer action. Check for background renewals, retries, and duplicate records for the same sign-in. If the source cannot distinguish them, show **Unknown** for customer logins. Count distinct eligible accounts across those same qualifying sign-ins for **Accounts signing in**.

Give “new users” a precise name. A first recorded visit, a newly created account, and a household's first saved item answer different questions. Select the milestone that supports the owner's decision.

To measure visitor-to-registration conversion, start with eligible visitors in a defined period. Count those linked to confirmed registrations within the same follow-up window. If permitted linkage or coverage is missing, report registration volume where known and mark conversion **Unknown**.

For retention, give each group of accounts the full return window. Report groups still in that window separately.

If collection is incomplete, identify the affected accounts or show **Unknown** for the group. Losing activity records can make retention appear to fall.

Use opening and closing totals for the same account scope. Net growth is closing accounts minus opening accounts. Reconcile it with creations, completed deletions, and other changes such as restores, merges, or transfers. Report any unexplained difference.

Confirm what completed deletion means in this app. Count distinct requests by request time and completed deletions by completion time. A disabled account can still exist. Current accounts alone cannot reconstruct completed deletions or historical account totals. Seek permitted aggregate snapshots or lifecycle records with sufficient coverage. If history is unavailable, show **Unknown** for those periods. Respect deletion and retention rules when proposing future aggregates.

## Application health dashboard

Check these areas alongside the app's main business tasks. Use the [existing alerts and dashboards](investigation.md#inventory-application-alerts-and-dashboards) to find current coverage.

| Area | What to investigate |
| --- | --- |
| Use and access | New and active accounts, returning accounts, successful sign-ins, distinct accounts signing in, and failed sign-ins. |
| Important tasks | Completed tasks, failed attempts, and time until the user can use the result. Keep the client and app release visible. |
| Application errors | Check [null reference errors and high-severity events](#application-errors) in the browser, application service, or iOS client. |
| iOS use and stability | Sessions, active devices, release adoption, crashes, hangs, and launch time. Check [iOS measurement limits](performance.md#check-the-ios-app). |

For an application that uses HTTP or HTTPS, offer the following 2 recommendations even if data is missing. Include both as distinct options in the Recommended set. In individual review, give each its own card. For an application without HTTP, record **Does not apply** and explain why.

| Candidate | What counts | Decision |
| --- | --- | --- |
| 5xx server errors | One eligible application request with a final status from 500 through 599. Status 503 is part of that total. | Which app operation needs investigation after a server error? |
| 403 access denials | One eligible application request with a final status of 403. Check intended permissions before labeling a denial unexpected. | Did a permission change block people who should have access? |

Use one observation point for each count. Check the [status and coverage rules](phase-1.md#example--does-the-app-record-http-503-responses). Review other status codes as evidence for existing alerts or an explicitly requested investigation. Keep the default HTTP recommendations to these two measures.

If an existing rule already matches a card, link it as **Existing**. In individual review ask **Do you want to define this KPI?** for each card. An owner can decline an existing or proposed measure. A silent owner has made no decision.

### Application errors

Consider two questions when reviewing an app release. Offer a card for each measure that supports a distinct decision. The owner can decline either measure. If an existing card answers the same question, offer a breakdown on that card.

| Candidate | What counts | Decision |
| --- | --- | --- |
| Null reference errors | Each confirmed occurrence where app code tried to use a missing object or value. Check the recorded error type or runtime diagnostic. | Which screen or operation needs a fix? |
| High-severity application events | Each distinct application event at a level included in the rule, whether or not it has an exception. | Which events need investigation after a release? |

For null pointer errors, look for the runtime's specific evidence. Examples include a Java `NullPointerException` or a Swift diagnostic that confirms a forced unwrap of `nil`. An empty field, a general crash code, or the word “null” alone leaves the cause **Unknown**.

For severity, check the app's logging configuration and the provider's mapping. Read the severity field to find the original level. Record the exact levels included, such as `FATAL`, `SEVERE`, or `CRITICAL`.

If a mapping is missing, report the original label and its observed count. For example, “The source recorded one SEVERE entry. Its effect on checkout is unknown.” Keep its contribution to a combined severity total **Unknown**.

Use a permitted event identifier or another verified link to count repeated copies once. Count separate occurrences of the same problem separately. A group of similar errors can contain many occurrences. If the sources cannot be matched, give separate counts and mark the combined total **Unknown**.

Mark the error as handled, unhandled, or **Unknown** according to the evidence. Check unhandled exceptions and iOS crash reports even when they have no severity field.

Use a task record to confirm a failed attempt. Use a crash report or equivalent termination evidence to confirm a crash. A high-severity label alone cannot prove either outcome.

A single occurrence can qualify as a null error and a high-severity event. It can also explain a 5xx reply. Keep these counts separate. For a rate of affected sessions, divide distinct affected sessions by eligible sessions with comparable coverage.

Show permitted totals by app version, platform, or affected task. Record any sampling or missing reports. Keep raw exception messages, stack traces, identifiers, and private values in the authorized source.

Sources checked December 7, 2026. [OpenTelemetry severity mapping](https://opentelemetry.io/docs/specs/otel/logs/data-model/#mapping-of-severitynumber) · [Java logging levels](https://docs.oracle.com/en/java/javase/21/docs/api/java.logging/java/util/logging/Level.html#SEVERE) · [Apple Swift runtime errors](https://developer.apple.com/documentation/xcode/addressing-crashes-from-swift-runtime-errors)

## Online store

Start with the questions the owner needs to answer. For example, how many orders came in, and how long have open carts been waiting?

| Category | Possible high-level KPI | Definition and implementation |
| --- | --- | --- |
| Sales | Orders placed | Count distinct orders when the server first accepts the order during the period. Group by store and order key. |
| Cart | Open carts | Count distinct eligible carts with items at the cutoff. Exclude converted, expired, and deleted carts. |
| Cart | Median open cart age | For each eligible open cart, subtract its creation time from the cutoff. Show the median in hours. |
| Cart | Median time since last cart activity | For each eligible open cart, subtract the latest qualifying customer action time from the cutoff. Show the median in hours. |

Match order states to the actual app. State how proposals treat cancellations, tests, and repeat attempts. **Paid orders** needs a separate payment rule.

Get creation time, last customer activity, and cart state from the cart service when available. Define which actions qualify. For a newly created cart, use creation time only if creation qualifies as an action.

An automatic refresh can update a general modification timestamp. Check the event owner and meaning before using that timestamp as customer activity. Mark missing timestamps and their coverage.

Suppose a shopper created a cart 48 hours ago and added an item 1 hour ago. Its age is 48 hours. Its idle time is 1 hour.

An idle cart can still convert. To propose **abandoned cart rate**, define the eligible cart group and a complete observation window. Specify the required terminal state or the proposed inactivity rule.

Label any idle threshold **Proposed** until the owner selects it. Exclude incomplete observation windows from a final rate. Preserve unknown results when state history or activity records are incomplete.

Use cart actions and checkout outcomes as collection points. Suggest an authorized store operations page for store-wide results. Keep each customer's cart page scoped to their own cart.

### Example · How long have open carts been idle?

This fictional store has a customer cart page and a private store operations page. The owner wants to investigate carts that stop changing.

| Phase 1 entry | Proposed value |
| --- | --- |
| Name and category | C1 v1 · Median open cart idle time · Cart |
| Definition | At the cutoff, take the median hours since the last customer change across open, nonempty carts for 1 store. |
| Source and gap | The cart service keeps state and creation time. It currently lacks a reliable time for the last customer change. |
| Page change | Save the last qualifying change after a successful customer add, removal, or quantity update. Show the aggregate on the operations page. |
| Coverage | For carts with missing history, show the result as **Unknown**. Record when complete tracking begins. |
| Check | At noon, open carts last changed at 08:00 and 10:00 have idle times of 4 and 2 hours. Expect a median of 3 hours. |

In the draft prompt for C1, require a local check with a converted cart and another store's cart. Adding either record must leave the expected median at 3 hours. Propose an idle-time alert only if the owner needs one.

### Other store measures

Choose a measure when its result would help the owner make the decision shown.

| Category | Candidate and rule | Decision |
| --- | --- | --- |
| Conversion | Paid checkout rate. Divide distinct checkouts with a confirmed payment by eligible checkouts started in the same group. | Investigate where buyers stop. |
| Sales | Average order value. Divide the discounted item total at placement for eligible orders by the number of those orders. | Review changes in order size. |
| Sales | Net sales. Subtract item discounts and applicable sales reversals from gross item sales. | Review sales changes by product. |
| Refunds | Refunded order rate. Find the share of paid orders with at least 1 confirmed refund during the review window. | Investigate products with frequent refunds. |
| Fulfillment | Late orders. Count orders still awaiting shipment after the promised shipment time. | Prioritize delayed shipments. |

Link checkout, order, payment, and refund records. Select the payment state that confirms success. Count retries and partial payments separately from completed checkouts.

Specify how long each checkout or order can qualify. Use the same eligible group for both counts. Show the rate as a percentage.

For amounts, specify currency, discounts, taxes, shipping, cancellations, and partial reversals. Avoid deducting the same reversal twice. Preserve any different rule that the store uses.

Keep currencies separate unless the project defines a conversion rule. An unpaid checkout alone cannot establish the value of lost sales.

## Household inventory

For a household inventory app such as PocketShed, use these examples as candidates. Check the app's actual records, features, and results with permitted evidence.

| Category | Candidate and proposed rule | Decision |
| --- | --- | --- |
| Activation | Count new households whose first item was saved within the chosen window. Divide by eligible new households with complete follow-up. | Decide whether to improve first entry. |
| Setup | Count distinct properties created and locations created during the period. Record the creation time and the household for each. | Investigate where users stop setting up their inventory. |
| Inventory growth | Count distinct new item records first saved in the period. Check retries, imports, and copies. | Determine whether households are building their inventories. |
| Continued use | Count distinct households with a confirmed item addition or qualifying update. Separate additions, updates, and households doing both. | Decide whether to improve repeat entry or editing. |
| Documentation | Track items gaining a saved photo, receipt, or other required evidence. Define improvement, such as a missing receipt becoming readable. | Identify the documentation step that needs attention. |
| Maintenance | Count distinct maintenance tasks marked complete in the period. Separately count distinct assets with qualifying completed work. | Decide where to improve maintenance reminders or scheduling. |
| Recall checks | Count completed checks with a saved outcome for the intended products. A completed check can find no matches. | Investigate incomplete checks and gaps in product matching. |
| Recall follow-up | Count distinct alerts with a confirmed review. Separately count alerts with a recorded resolution and resolution time. | Identify reviewed alerts still awaiting action. |
| Reports and exports | Track completed reports and exports with usable output for the permitted reader. Link requests, jobs, and output checks. | Investigate missing, empty, or unreadable outputs against the requested contents. |

Separate a button press, an attempt, a local acceptance, and a confirmed save. A pending offline edit becomes a saved outcome when the agreed source confirms it. Opening a recall page gives evidence of a visit. Confirm the check from its outcome, the review from its record, and the resolution from its separate record.

Distinguish a total at a cutoff from activity during a period. Five properties owned today do not establish how many were created this month. Current photo coverage cannot establish which items gained a photo last month. Check permitted history for the change and its time.

For a household view, use only that household's records. Count each item once at the selected time. Keep archived items separate.

Use a separate authorized scope for measures across households. Photo coverage cannot prove that the inventory includes every possession. An estimated item value is not a sale.

## Active and inactive users

Consider these measures when repeat use matters for the app. Identify the eligible account population, observation window, time zone, and qualifying action before counting.

| Category | Possible KPI | Counting rule |
| --- | --- | --- |
| Engagement | Active users | Count each eligible user once if a qualifying action occurred in the window. Repeated actions count once per user. |
| Engagement | Inactive users | Count eligible users with zero qualifying actions in the same window when the complete activity history is available. |

For a store, the qualifying action might be a signed-in customer adding an item or placing an order. Use the project’s rule if one exists. Mark any new window and action as proposed.

Define when a user becomes eligible. Decide how the rule treats new, guest, test, disabled, and deleted accounts. Use the same account scope and identity key across permitted web and app activity.

Use the eligible account list as the starting population. Match qualifying activity to that list. An event stream alone omits people who took no action.

Subtract active users from eligible users only when both counts cover the same complete population and window. If tracking started mid-window, show **Unknown** for the affected inactive count. Record the earliest complete window.

As a fictional check, take 4 eligible users with complete records. If 1 user performs 3 qualifying actions, expect 1 active and 3 inactive users.

## Investigate breakdowns

Check which group could change the owner's decision. Consider category, brand, model, property, entry method, and relevant user groups. Record the authorized audience, population, period or cutoff, numerator, denominator, and unit. Count item records or physical quantities consistently. A row can represent several physical items.

**Fictional example.** At one cutoff, 10 eligible records have the category Refrigerator. Of those, 3 have brand GE, 5 have another brand, and 2 have unknown brand.

GE accounts for 3 of 10 recorded refrigerators (30%). The unknown brands remain in the denominator. Report records with missing category separately because their product type is unknown.

Use consistent category and brand names. Document verified aliases and keep unresolved values visible. Label each share as a result for the recorded sample. It cannot establish market share. Use a property breakdown only within the reader's permitted scope.

Business-wide results require an authorized audience and aggregation that protects households. Count contributing households as well as item records. Check whether totals or overlapping filters reveal a hidden group. Combine or withhold enough detail to protect the contributors.

### Before offering a region filter

Name the decision and what the region describes. A customer can supply an account region. A sign-in service can estimate the location of an event. Give each a separate label. An account can sign in from several regions in one period. State how this affects totals across regions.

Verify the source, time, permitted audience, and level of detail. Keep unavailable locations in **Unknown**. If the source is unclear, leave the filter off the card. Use permitted regional totals. Keep addresses, coordinates, IP addresses, and private identifiers out of business reports.

## Explain the results

For each question, give the observation, interpretation, and decision separately. State the counts, units, periods, and definitions behind each comparison. Include both counts for a rate. Mark changes in coverage or rules. A trend alone cannot establish its cause.

| Question | Measures to read together |
| --- | --- |
| Are we gaining or losing accounts? | Opening and closing totals, creations, completed deletions, and other changes. |
| Are new households getting their first useful result? | Eligible new households and those with a first saved item after the same observation time. |
| Are people continuing to use the app? | Comparable retention groups and active accounts under the same meaningful action rule. |
| Are households building and maintaining their records? | Households with saved additions or edits, new items, and improved documentation. |
| Are households maintaining assets and acting on recalls? | Completed maintenance tasks, distinct assets maintained, completed checks, reviewed alerts, and recorded resolutions. |
| Which journeys need improvement? | Successful outcomes alongside failures, incomplete attempts, and ready times under comparable conditions. |

If the evidence cannot answer a question, show **Unknown**, identify the missing evidence, and name the next check. If several explanations fit, describe them as possibilities.

## Expand one page on request

For **Expand the cart page**, identify the page, role, parent KPI, and decision. Use the page the owner names. Keep the initial review at the app level by default.

Show useful detail such as time since the last item change, cart size, or checkout completion for those carts. Explain which source records establish each result. Mark missing sources and any new tracking as proposed.

Link each new definition to the parent by ID and version. If an expansion adds or changes a definition after report approval, reopen that part of Phase 1. Use the selection question for each new KPI. For a changed KPI, ask only about the affected settings. Present the revised report and register for approval before Phase 2 uses them.

## Service

| Category | Candidate and rule | Decision |
| --- | --- | --- |
| Workload | New requests. Count distinct requests the service saved during the period. | Review incoming work before assigning staff. |
| Workload | Open work. Count distinct requests or jobs still open at the cutoff. | Review assignments and capacity. |
| Timeliness | Overdue work. Count open jobs past a recorded deadline at the cutoff. | Examine delayed jobs. |
| Responsiveness | First response time. Measure the median time from receipt to the first staff response. | Review staffing and unanswered requests. |
| Task completion | Completed visits. Count distinct booked visits with a confirmed completion record during the period. | Compare completed work with the schedule. |
| Resolution | Resolution time. Measure the median time from request creation to resolution for requests resolved during the period. | Investigate long delays. |

Select measures for the service that the project provides. Identify the job, request, or visit key. Keep cancellations, reopened work, and jobs without deadlines visible.

Exclude automatic replies from staff response times. Show unanswered and unresolved work separately. State how business hours, pauses, and reopened requests affect the clock.

## Paid subscriptions and advertising

If the project sells only subscriptions, consider the 2 subscription measures. If it sells only ads, consider ad payments. If it sells both, keep the 2 sources of money separate.

| Category | Candidate and rule | Decision |
| --- | --- | --- |
| Collections | Subscription fees collected. Add subscription fees settled during the period. Subtract subscription refunds confirmed during that period. | Compare fee changes with the number of paying subscriptions. |
| Collections | Ad payments received. Add advertiser payments settled during the period. Subtract ad refunds confirmed during that period. | Check unpaid ad invoices before you estimate future payments. |
| Subscriptions | Paying subscriptions. Count each subscription once if the service retained part or all of a fee settled during the period. | Compare new subscriptions and renewals before you change the fee. |

For collections, exclude tax and unpaid amounts. Show each currency separately, before processing fees and other costs. Buying ads is a cost.

Use each payment and refund record once. Link each refund or chargeback to the original payment. State how chargebacks affect each rule so you never deduct a reversal twice.

For paying subscriptions, check retained fees at the cutoff. Exclude free trials, unpaid renewals, duplicate charges, and fully reversed fees. Include cancelled subscriptions with a retained fee.

Keep cash collected, recurring revenue, and earned revenue separate. An annual subscription can stay active for months without another payment. Count subscriptions separately from people.

<a id="other-tasks-and-research"></a>

## Research suitable measures

Research both general app health and the specific user journeys before selecting candidates. Use current official documentation, authoritative industry sources, and primary research. Open the source and check that it supports the proposed measure. A rare task can succeed without frequent visits.

Use generic terms for the industry, task, and outcome in public searches. Keep project names, private URLs, customer data, identifiers, record contents, queries, and source code out of searches. Use only permitted local evidence for project facts.

In private notes, link the source to the candidate. Record the date checked and publication or update date when shown. Summarize the source's definition, explain why it fits the business question, and record how the local rule would differ. Treat external rules and targets as proposals. Check actual behavior against permitted project evidence.

If the owner restricts public research, honor that limit. If a source is unavailable, mark the research gap. Continue with permitted evidence and proposals, and distinguish them from verified findings.

## Sources for the starting lists

These examples were checked on 2026-12-06. Recheck the applicable source for each review.

- Start with the user's goal. Identify a result you can observe and a measure that supports the owner's decision. [Google's HEART research](https://research.google/pubs/measuring-the-user-experience-on-a-large-scale-user-centered-metrics-for-web-applications/) · [GOV.UK guidance on choosing service measures](https://www.gov.uk/service-manual/measuring-success/how-to-set-performance-metrics-for-your-service)
- For a task completion rate, identify when an eligible user starts and what counts as finishing. Check whether failures before the system accepts work are visible. [GOV.UK guidance on completion rates](https://www.gov.uk/service-manual/measuring-success/measuring-completion-rate)

- Acquisition by visitor and acquisition by session answer different questions. Retention groups can help compare users with the same start date. [Google Analytics acquisition](https://support.google.com/analytics/answer/14731736?hl=en) · [Google Analytics retention](https://support.google.com/analytics/answer/11004084?hl=en)
- Google's “new users” measure uses a first visit or first app open. A registration measure needs evidence of account creation. [Google Analytics user metrics](https://support.google.com/analytics/answer/12253918?hl=en)
- Auth0 documents successful log entries from silent authentication. Check which evidence confirms a customer sign-in in the actual app. [Auth0 successful login records](https://support.auth0.com/center/s/article/empty-data-details-prompts-array-in-auth0-success-login-logs)
- Network routing can affect a sign-in location estimate. Check the source before comparing regional counts. [Microsoft Entra sign-in details](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-sign-in-log-activity-details)
- Log retention can differ by report and configuration. Use the project's actual coverage when assessing historical results. [Microsoft Entra retention](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/reference-reports-data-retention)
- Sales fields and session-based checkout measures support different store decisions. Check whether the unit is an order or a session. [Shopify analytics fields](https://help.shopify.com/en/manual/reports-and-analytics/shopify-reports/report-types/analytics-fields) · [Shopify behavior reports](https://help.shopify.com/en/manual/reports-and-analytics/shopify-reports/report-types/default-reports/behaviour-reports)
- Home inventory tasks include documenting belongings, grouping items, and exporting records. Public recall data can inform a product check. The app needs its own evidence of checks and resolutions. [NAIC home inventory](https://content.naic.org/consumer/home-inventory) · [CPSC recall data](https://www.cpsc.gov/Recalls/CPSC-Recalls-Application-Program-Interface-API-Information)
- Resolution clocks can use different rules for the same service task. [Atlassian resolution clocks](https://support.atlassian.com/jira/kb/the-difference-between-resolution-time-and-time-to-resolution-in-jsm/)
