# Guided review

## Prepare the proposal

1. Read the current project decisions and any saved review.
2. Give the review a version and a scope.
3. Show the complete register and dashboard plan for the requested scope.
4. For a guided review only, explain the first open decision in the same message.

For a proposal alone, stop after you show the plan. Leave all new choices pending. Do not ask for approval.

For a full draft without decisions, show the comparisons and check the rules. Skip all approval questions. Proceed to the requested build with open decisions marked **Pending**.

Use the project's review format if available. Otherwise, use these files in a private review folder.

| File | Contents |
| --- | --- |
| `KPI-FINDINGS.pdf` | Illustrated phase 1 findings for the version and scope examined |
| `KPI-REGISTER.md` | Task types, candidate comparison, definitions by category, coverage, evidence, checks, gaps, and glossary |
| `DASHBOARD-PLAN.md` | Proposed dashboard, comparison cards, and decision history |
| `STATUS.md` | Mode, step, version, scope, evidence version, completed checks, open decisions, and next task |

For an audit, provide the register. For a short check, a table in the conversation can be sufficient.

Save earlier versions. Keep 1 current status file. Do not replace an unrelated project file.

Use the [Phase 1 report](phase-1.md) as the record of the initial findings. Preserve that report and its matching register when you add proposals or decisions. Link later changes to the initial findings.

## Plan the dashboard

Group dashboard items by the decisions that the intended user makes. Link each item to its KPI ID and category.

Start with the primary result. Put supporting measures and safeguards where the user can examine the cause or risk.

For each item, specify the label, unit, chart or table, time range, filters, refresh time, and next action. Check that the user has permission for the action and the underlying data. Identify proposed actions that the application does not support.

Name the role that reviews the result and how often the review occurs. Mark suggested review times as proposed. A data refresh can occur more often than a review.

Show the counting rule in the help text. Distinguish zero, no eligible records, unavailable data, and data that is late.

Use a text label with each status color. Use a target or alert threshold only if the owner approved it.

List missing data separately. Propose the minimum event or record fields needed for each gap.

Identify the source, trigger, duplicate rule, access limits, and test. Exclude personal data from proposed events and logs.

Show a labeled sketch. Identify synthetic values. Use the approved site styles when available.

A sketch does not prove that the application displays a result.

In a guided review, explain that [phase 5](phase-5.md) can turn the plan into an editable dashboard. Offer the build after the final review only if the owner has not chosen.

## Show 1 decision in a guided review

Give the choice a stable decision ID. Identify the related KPI versions, scope, and affected dashboard items. Attach the relevant sanitized screen and evidence references when available.

Use the same set of source data and the same access scope. Show which records each rule selects. Keep the filters and period unchanged unless the decision changes them.

Show the arithmetic. If records are missing, mark the effect on the actual count as **Unknown**. You can use a separate fictional example to explain the change.

If the current rule is unknown, label it **Unknown**. If no current rule exists, compare the proposed rule with a reasonable alternative when useful.

### Example decision D-01

**Which items need a photo?** This example uses 10 fictional items. All 10 items are active.

| | Current rule | Proposed rule |
| --- | --- | --- |
| Label | Documented items | Photo coverage |
| Items to count | Items with a photo and a receipt | Items with a photo |
| Result | 3 of 10 items (30%) | 8 of 10 items (80%) |

Use **Photo coverage** to find items without photos. The dashboard action is **View the 2 items without photos**. The proposed rule does not measure receipt coverage.

The increase of 50 percentage points comes from the change in the rule. No item changed. Keep earlier results separate unless you can calculate them again with the same rule.

**Do you want to keep the current rule, approve the proposal, revise it, defer it, or reject it?**

## Record the answer

Wait for the owner. Offer **Keep** only for a known current rule. The owner can retain a label while its counting rule remains unknown.

Offer **Approve** only for a defined rule with a version and scope. The owner can approve a definition before data is available. Leave its result unverified.

Show several choices together only if the owner requests it. Record a separate answer for each choice.

| Answer | Action |
| --- | --- |
| Keep | Retain the specified current rule for the stated scope. |
| Approve | Select the displayed version of the proposed rule for the stated scope. |
| Revise | Show the revised rule and calculation. Leave the choice open. |
| Defer | Record the reason if known. Leave the rule out of the approved scope. |
| Reject | Exclude the proposed change. Preserve the current evidence. |

Record each answer once in the decision history. Link the register and status file to that decision. Include the date, version, scope, and dependent choices.

A question, silence, or an ambiguous answer leaves the choice open.

If a rule changes, reopen the decisions that depend on it. Preserve other decisions. A request to compare alternatives leaves the approved rule in effect.

If the owner stops, save the checkpoint without asking the next question. On resume, check for changed sources before you reuse prior results.

## Complete the review of the rules

1. Repeat the affected checks.
2. Rebuild the register and plan from the decision history.
3. Show the revised version, scope, selected rules, exclusions, and remaining gaps.
4. For a guided review, ask for approval of that version and scope.
5. Record any answer separately from the individual choices.
6. If the customer wants to continue, follow [phase 5](phase-5.md). Respect any request to stop with the plan.

Use a **Findings review** section. List confirmed issues by severity. Give the source, practical effect, status, recommended action, and retest result.

Summarize [source coverage](sources.md) and the counts of existing, proposed, and selected rules by category. Explain which sources support current totals or history. List the access, records, or tests still needed for each connection.

Identify unverified concerns separately. State when there are no confirmed findings.

Include the language checks and limits. Give the next assistant the version, file locations, approved scope, and next task. Keep implementation and release decisions separate.
