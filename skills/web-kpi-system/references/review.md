# Phase 2 · Design

## Start with the approved report

1. Read the Phase 1 PDF, matching register, and approval record. Check the exact report version and scope. If approval is missing, ambiguous, or for a different version, return to the [Phase 1 report approval](phase-1.md#check-and-deliver). Keep Phase 2 closed until the owner approves the presented version.
2. Restore each decision card ID, linked permanent KPI ID, rule version, and Yes/No decision from that package. For selected rules, reuse the definition, period, time zone, filters, audience, display page, source, example, and confirmed notes. Leave declined cards in the history.
3. Identify the first open implementation decision. For example, a KPI can have a defined display page while the decision to add it there is still open.

Use the [data plan](data-plan.md) to propose one collection and storage design. If the register proposes changes to logs, storage, permissions, or retention, review their scope, cost, reader access, and owner. Record which changes can proceed. Keep unapproved changes in the plan.

If the approved report has no selected KPIs, record that result and the absence of planned KPI changes. End the guided review unless the owner requests other work.

For a planning request, show the requested comparisons or draft prompts and leave implementation decisions pending.

Use the project's review format if available. Otherwise, use these files in a private review folder.

| File | Contents |
| --- | --- |
| `KPI-FINDINGS.pdf` | Approved Phase 1 audit, selected definitions, and separate exclusions |
| `KPI-REGISTER.md` | The matching definitions, affected pages, implementation steps, checks, and evidence |
| `KPI-IMPLEMENTATION-PROMPTS.md` | Draft changes for selected rules and pages. The register can also contain these prompts. |
| `DASHBOARD-PLAN.md` | Optional plan for a sample dashboard, when requested |
| `STATUS.md` | Mode, step, version, scope, evidence version, completed checks, open decisions, and next task |

For an audit, provide the register. For a short check, a table in the conversation can be sufficient.

Save earlier versions. Keep 1 current status file. Do not replace an unrelated project file.

Keep the approved pair intact. Record later implementation decisions in the decision history. Link each to the exact report, original card, permanent KPI ID, and rule version.

## Plan the dashboard

Group dashboard items by the decisions the reader needs to make. Link each item to its KPI ID and category.

Start with the primary result. Put supporting measures and safeguards where the user can examine the cause or risk.

For each item, specify the label, unit, chart or table, time range, filters, refresh time, and next action. Check that the user has permission for the action and the underlying data. Identify proposed actions that the application does not support.

Name the role that reviews the result and how often the review occurs. Mark suggested review times as proposed. A data refresh can occur more often than a review.

Show the counting rule in the help text. Distinguish zero, no eligible records, unavailable data, and data that is late.

Use a text label with each status color. Use a target or alert threshold only if the owner approved it.

List missing data separately. Propose the minimum event or record fields needed for each gap.

Identify the source, trigger, duplicate rule, access limits, and test. Exclude personal data from proposed events and logs.

Use this section for an optional [Phase 6 dashboard](phase-6.md) or a requested dashboard plan. Label any sketch and fictional values. Use the approved site styles when available.

## Show 1 decision in a guided review

Start with the open implementation choice. Record it against the original Phase 1 card. Give the new implementation decision its own identifier when needed. Explain the benefit, proposed change, test, and known limits using the approved definition. Use the owner's terms for each page and role.

Identify the KPI, version, role, and records covered by this choice. Name the source page and the page that shows the result. Explain how to test the change.

Attach permitted evidence and the matching draft prompt. If the owner asks for more detail on a page, [expand that page](selection.md#expand-one-page-on-request).

Use the same set of source data and the same access scope. Show which records each rule selects. Keep the filters and period unchanged unless the decision changes them.

Show the arithmetic. If records are missing, mark the effect on the actual count as **Unknown**. You can use a separate fictional example to explain the change.

If the current app rule is unknown, label it **Unknown**. Use the approved definition to explain the intended result.

### Example implementation decision

In this fictional example, the owner approved report version 3, including **dc02 · I2 · Photo coverage v1**. The open choice is whether to add it to the local Inventory page. The existing **Documented items** count also requires a receipt. The comparison uses 10 fictional active items.

| | Current app rule | Approved Phase 1 rule |
| --- | --- | --- |
| Label | Documented items | Photo coverage |
| Items to count | Items with a photo and a receipt | Items with a photo |
| Result | 3 of 10 items (30%) | 8 of 10 items (80%) |

Use **Photo coverage** to find items without photos. The proposed page action is **View the 2 items without photos**.

The increase of 50 percentage points comes from the change in the rule. No item changed. Keep earlier results separate unless you can calculate them again with the same rule.

**May I add Photo coverage v1 to your local Inventory page?**

## Record the answer

Wait for the owner. Record which action the answer authorizes. Approval of the Phase 1 report permits reuse of its definitions. A local app change needs authorization for that change.

Group changes with the same scope and access into one explicit plan decision. List exceptions separately. Record a separate answer for each choice.

| Answer | Action |
| --- | --- |
| Keep | Retain the current app behavior for this scope. |
| Approve | Record the exact action, KPI version, page, and scope that the owner authorized. |
| Revise | Amend the implementation plan. If a definition changes, use the report revision procedure below. |
| Defer | Leave this change for a later decision. |
| Reject | Exclude the proposed implementation change. Preserve the Phase 1 record. |

Record each answer once in the decision history. Link to the exact approved register entry and the draft prompt. Update the status file with the date, version, pages, role, scope, and dependent choices.

A definition can have approval while its proposed page change still needs a decision.

A question, silence, or an ambiguous answer leaves the choice open.

If the owner requests a definition change, return the affected KPI to Phase 1. Keep the permanent KPI and card IDs, the earlier rule version, and its decisions. Reuse settled answers and resolve only changed settings.

Issue a revised PDF and matching register. Inspect every page. Get explicit approval of that version before resuming Phase 2.

Reopen only the affected implementation decisions. A request to compare alternatives leaves the approved rule in effect.

If the owner stops, save the checkpoint without asking the next question. On resume, check for changed sources before you reuse prior results.

## Complete the review of the rules

1. Repeat the checks affected by the decisions.
2. Use the decision history to prepare implementation prompts that reference the approved register.
3. Show the exact rule versions, pages, data sources, and acceptance tests selected for the next phase.
4. Record any remaining decisions and excluded changes.
5. Confirm the scope of local implementation if existing authorization leaves it unclear.
6. Use [Phase 3](delivery.md) for authorized local app changes. For a planning request, deliver the reviewed prompts.

Use a **Findings review** section. List confirmed issues by severity. Give the source, practical effect, status, recommended action, and retest result.

Summarize [source coverage](sources.md) and the counts of existing, proposed, and selected rules by category. Explain which sources support current totals or history. List the access, records, or tests still needed for each connection.

Identify unverified concerns separately. State when there are no confirmed findings.

Include the language checks and limits. Give the next assistant the version, file locations, approved scope, and next task. Keep implementation and release decisions separate.
