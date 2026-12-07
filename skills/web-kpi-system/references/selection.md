# Select key performance indicators (KPIs)

Identify the task first. Use the applicable starting list to find possible measures. A list does not establish a requirement, a target, or evidence of use.

## Identify the task type

1. Identify the person who needs to act and the decision that person needs to make.
2. Trace the task from the first action to the result.
3. Record the evidence for the task type and the source that confirms the result.
4. Mark the task type as **Confirmed**, **Inferred**, or **Unknown**.
5. Select a starting list for each supported task.

Use owner statements, task screens, source code, saved records, and report definitions. A name, a price field, or a payment button alone cannot establish the application type.

If the owner or direct evidence identifies the task, use **Confirmed**. If only indirect evidence supports it, use **Inferred**. Otherwise, use **Unknown**.

| Evidence | Starting list |
| --- | --- |
| Customers order products online | Online store |
| People record their belongings by household | Household inventory |
| People request, book, perform, or resolve work | Service |
| Customers pay subscription fees or advertisers pay for ad space | Paid subscriptions and advertising |
| The project supports several of these tasks | Use the applicable lists by task. Keep shared definitions in 1 entry. |
| The evidence supports another task or leaves the outcome unclear | Use the research procedure below. |

For example, a business can sell parts and book repairs. A paid order cannot confirm a completed repair. If the business only invoices repairs, skip retail checkout measures.

## Compare expected measures with current KPIs

1. List project requirements and candidates that fit the task and decision.
2. Search the project for each measure by name, alternate labels, fields, queries, and counting rule.
3. Compare the population, unit, filters, period, and rule with each related register entry.
4. Record the comparison in the register.
5. Recommend the first measure the person can use to make the decision.

For each candidate, show the task, category, rule source, related KPI identifiers, comparison result, and reason. Identify the supporting project evidence. Keep project requirements, list suggestions, and external examples distinct.

| Comparison result | Evidence |
| --- | --- |
| Existing | The project uses the same rule. Link the entry, even if its label differs. |
| Different rule | The same label or intended outcome has a different counting rule. Preserve both definitions. |
| Can calculate | The required data exists. The review found no matching calculation in the examined sources. |
| Data missing | A known gap prevents calculation. Name the missing fields or links. |
| Unknown | The review cannot establish the rule, coverage, or data availability. State the next check. |
| Does not apply | The task or decision excludes this measure. Give the reason. |

Give a result for each related report. For example, a rule can match the mobile report and differ from the website report.

State separately whether the data supports the calculation. With partial evidence, you can report **Can calculate** and **Existing use unknown** together. A partial search cannot prove absence.

Keep verification and approval separate from this comparison.

Prioritize by decision value, risk, and data availability. State what to track now, what needs more evidence, and what to leave out. Explain why.

Keep existing KPIs visible even if they do not fit a list. Record important exclusions together. Avoid a dashboard item for every candidate.

## Online store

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

| Category | Candidate and rule | Decision |
| --- | --- | --- |
| Activation | First saved item. Find the share of new households that save an item within the selected period after creation. | Improve the first entry process. |
| Data quality | Photo coverage. Find the share of active items with at least 1 saved photo. | Show which items need photos. |
| Data quality | Receipt coverage. Find the share of applicable active items with a saved receipt. | Show which records need receipts. |
| Reliability | Export success. Find the share of eligible export requests that produce a readable file within the selected period. | Investigate failed or incomplete exports. |

For a household view, use only that household's records. Count each item once at the selected time. Keep archived items separate.

Use a separate authorized scope for measures across households. Photo coverage cannot prove that the inventory includes every possession. An estimated item value is not a sale.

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

## Other tasks and research

For any application, consider acquisition, activation, retention, reliability, and performance when they support a decision. Define meaningful use before you measure repeat use. A rare task can succeed without frequent visits.

1. Search project goals, help text, approved reports, and task records for the intended outcome.
2. If the task is unclear, ask which result matters or state the missing evidence.
3. If the lists are insufficient, research the task in public primary sources when permitted.
4. Record the source link, date, suggested rule, and reason it fits.
5. Adapt the rule to the local evidence and compare it with the register.

Use generic terms for the industry, task, and outcome in public searches. Exclude project names, private URLs, source code, identifiers, and records. Prefer official product documentation, industry bodies, and published research.

Respect requests for local evidence only. If research is unavailable, derive provisional measures from the known task.

Keep each confirmed task type. If the goal is unclear, leave the outcome KPI open. If records are unavailable, leave its value unverified.

External sources cannot prove project use or authorize a target. Preserve approved local rules. Show any proposed change separately.

## Sources for the starting lists

The lists contain proposed rules. These sources describe related tasks or calculations.

- [Shopify analytics fields](https://help.shopify.com/en/manual/reports-and-analytics/shopify-reports/report-types/analytics-fields) describes sales and order value.
- [National Association of Insurance Commissioners](https://content.naic.org/consumer/home-inventory) describes item photos, room groups, and exports.
- [Atlassian resolution clocks](https://support.atlassian.com/jira/kb/the-difference-between-resolution-time-and-time-to-resolution-in-jsm/) explains how clock rules change a result.
