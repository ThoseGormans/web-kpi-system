# Investigation and verification

## Establish the scope

Use the owner's description, prior decisions, project instructions, and permitted evidence. Ask about the app's purpose only if it remains unclear. Identify the role, task, and record that matters to the owner. Keep a service update or fictional exercise within that scope.

In Phase 1, inspect both sides of the app. Read the permitted pages, screens or walkthrough to learn what people can do. Follow those actions through the current code to the records or services that confirm success. Start with the main journeys and use safe references to the files or screens checked. A description, an installed payment library or a page label alone is insufficient proof of an active payment flow.

If the app or code is unavailable, identify the missing evidence and limit the findings to what you could check. Use the remaining evidence and mark uncertain features **Unknown**. Ask about an unresolved fact only when its answer changes the baseline. Leave KPI choices and rule preferences for Phase 2.

## Select the evidence

For each applicable [baseline measure](selection.md), check the smallest permitted source that can establish the result. An existing application record, read-only report or log is often sufficient. Use the [source guide](sources.md) to check what it records and which dates it covers.

| Evidence | What it supports | Limit |
| --- | --- | --- |
| Screen or screenshot | Visible label, filters, and result for the observed role | A displayed total alone cannot establish the underlying calculation. |
| Source code | Counting rule, producing operation, access checks for that version | A code path alone cannot prove execution in a particular environment. |
| Saved records or logs | Outcomes, times, or attempts within their known coverage | Missing entries have no reliable meaning when collection is incomplete. |

## Follow each task in both directions

For the selected task, find what the app records on success. Where a number already exists, trace it back to its query and source. Distinguish a click, a request, and a confirmed completion. Count a retried operation once when its stable record key proves one outcome. Use a completion timestamp for new completions and a cutoff for current totals.

For example, a backup request proves an attempt. A recorded successful finish can support a count of completed backups. Testing restore or repairing backup creation is a separate task.

## Inventory application alerts and dashboards

Use an existing alert or report as evidence when it contains a relevant rule. A report can also [guide the sample layout](phase-6.md#reuse-a-document). Check its calculation independently, even if the owner wants to keep the design.

Inventory all application views only for a requested audit of those views. Keep the inventory within the permitted clients, roles, and sources.

For an alert, distinguish its configured trigger, an actual notification, and the user's response. For a dashboard, record the counting rule, audience, time window, and source of the relevant number. For a requested inventory, retain the existing entries even if their KPIs were declined. List restricted views and the limits of the search. A basic KPI review does not require dashboard design or an infrastructure inventory.

## Inspect signed-in screens when authorized

Use an authorized session only if it supplies evidence the review needs. Follow project rules for sign-in. Keep credentials, session data, private identifiers, and customer content out of review files. Respect access limits. Continue independent checks when a screen or source is unavailable.

## Review the code

For each main journey, inspect the entry point, handler, and record writer or service response. Check which paths and feature settings apply to the reviewed version. Where a KPI already exists, trace its reader, calculation and access filter. A payment button wired only to test code does not establish customer payments in the reviewed environment. Record the limits of the inspection. Report unrelated defects separately.

## Record coverage

For each recommendation, put the source, coverage, limits, and one practical check in the [register](register.md). Record the period, scope, and evidence that support the result. Describe a missing field, missing history, or restricted source before planning a change. Record unseen pages only when they affect the result or the requested audit.

## Check a KPI

For a single question, first decide if the records can answer it. If a link is missing, name the gap and what would settle it. Keep a different measure separate.

For example, visit totals alone leave returning customers **Unknown**. Ask whether the app can recognize the same customer across visits. Do not ask for their names or identifiers. Confirm what “returned” means and check coverage of earlier visits before counting distinct customers. If matching is impossible, offer the visit count under its own name.

1. Match the rule version, reporting period or cutoff, filters, and permitted account scope.
2. Obtain an independent expected count from suitable source evidence. Compare it with the observed result for that scope.
3. Record the result and the evidence used. If the counts differ, trace the first difference locally.

| Result | When to use it |
| --- | --- |
| Match | Comparable values agree with the rule for the stated records and period. Name the environment or fictional case. |
| Difference | Comparable values disagree or the current rule counts a different outcome. State which check failed. |
| Unverified | Evidence is missing, values are Unknown, or the scopes differ. Explain the limit. |

A second run of the same query can repeat its error. A storage readback can confirm that a write persisted. Fixtures can check arithmetic. A verified live measurement needs permitted evidence of the actual outcome and comparable result in the stated environment. Leave live verification open when that evidence is unavailable.

For [Check my dashboard](phase-7.md#check-my-dashboard), name the affected totals and the last time each was checked. If a saved check no longer applies, reopen the connection and explain what needs verifying.

## Select relevant test cases

Choose the smallest check that could expose a wrong count. For example, a repeated confirmation for one booking should still give one completed booking. Add relevant boundary and access checks when a change affects dates or customer isolation. Follow the project's required checks. For a rate, check both counts and an empty denominator. Use **0** only for a complete source with no qualifying outcomes. Use **Unknown** for a gap.
