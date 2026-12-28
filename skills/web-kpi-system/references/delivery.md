# Turn an approved KPI into an application change

Phase 1 defines the selected KPIs and ends when the owner approves the exact PDF and register version. Phase 2 uses these definitions to review the proposed changes. Phases 3 to 5 implement authorized changes, check the result, and release the tested version for user testing.

Use the selected project’s instructions, existing tools, branch, and authorization for each action. In a plan-only task, give the owner the prompts and stop at the requested phase.

## Write the implementation prompts in phase 1

Give each completed, selected key performance indicator (KPI) a draft prompt. Link it to the Phase 1 decision ID, permanent KPI ID, and rule version in the register. Use the evidence, source page, display page, reader, and acceptance example from that entry. Mark uncertain paths, fields, and operations as proposed. Keep excluded recommendations out of the implementation prompts.

Save the prompts with the versioned register or in `KPI-IMPLEMENTATION-PROMPTS.md`. Include links in both directions. Put shared work in one prompt when measures share a page or read operation.

Write the prompt for someone opening the project in a new chat.

Include the full rule and test, or reference the exact register path, review version, and KPI version. Tell the assistant to read that entry before editing. If the entry is unavailable, request it or use the complete attached definition.

1. Identify the KPI, rule version, audience, scope, and page.
2. Identify the existing source and access checks. Describe any missing field or proposed event.
3. Specify the collection point, calculation, unit, time zone, period, exclusions, and treatment of retries.
4. Specify the display label, permitted action, freshness information, and handling of missing data.
5. Use the selected feed plan. Test that the expected history is readable, repeated updates keep the same counts, and missing periods appear as unknown. Distinguish simulated checks from observed history.
6. Give a small acceptance example and a failed read or access check. Name applicable project checks. Record any external data dependency that prevents the app from showing a reliable result.

For an existing KPI, the prompt can direct the assistant to keep and check the current calculation. If the source is unknown, specify how to find it before writing code. Use verified storage locations and restrict private measurements to authorized readers.

### Example of a draft prompt

> **Draft · C2 version 1 · Idle carts · Store owner**
>
> Show the count on the private Carts page. Use the cart service’s owner-scoped read. Confirm the actual timestamp field before editing.
>
> Count each open, nonempty cart once at the cutoff if its last shopper update was at least 24 hours ago. Exclude ordered or expired carts. Ignore automatic maintenance writes.
>
> Test 3 open carts with idle times of 23, 24, and 30 hours. Expect 2. Exclude a fourth cart from another store.
>
> Show Unknown if an eligible cart lacks its last shopper update. Show the cutoff beside the total.
>
> Use this prompt once the owner approves this rule, page, and local implementation. Run the cart page and access tests.

The 24-hour threshold belongs to this fictional example. In Phase 1, explain and resolve the threshold for the store. Reuse the selected threshold in Phase 2.

## Phase 3 · Implement locally

Apply the [approved collection design](data-plan.md#implement-and-prove-the-path) through Phases 3 to 5. Read the approved register, selected prompts, and decision history. Check for separate permission to change the local app. Choosing a KPI or approving its report does not grant that permission. Confirm the current version of the affected code. Use existing measurements when their rules and access scope match.

1. Follow the page action to its server handler, saved outcome, and report. Use the project’s existing permission checks.
2. Apply only the approved changes. Derive the account and role from the verified session before each read.
3. Record events only when the rule needs them. Reuse a stable event or record key for retries.
4. Implement the agreed calculation. Preserve the distinction between zero, an empty eligible population, missing data, and a late update.
5. Add the KPI to its approved display page. Include the unit, period, and action it supports.
6. Record each implemented version, changed location, new setting name, and remaining gap in the private status.

If an approved plan depends on a different source or wider audience, reopen the affected decision. Complete the independent approved changes. Keep secrets, raw identifiers, and sensitive fields out of browser code and logs.

## Phase 4 · Validate locally and fix bugs

Compare the **implemented** result with an independent count from permitted records. Record the versions of the app, KPI, fixtures, and evidence. Retain the case that exposed any confirmed counting error.

| Check | Example |
| --- | --- |
| Definition and arithmetic | Count distinct records after exclusions. For a rate, verify the numerator and denominator. |
| Time | Check the exact cutoff, time zone, and both sides of any inactivity threshold. |
| Duplicate and late records | Retry the same event and confirm it counts once. Recalculate after a late update. |
| Source failure | Check missing, empty, partial, stale, and inaccessible records. Verify the message for each case. |
| Isolation | Use local fictional accounts with matching record keys. Check direct access, the API, and the page. |
| Page behavior | Check the permitted reader, label, value, period, filters, details, and existing actions. |
| Regression | Run the relevant project tests, build, and configured local checks. Inspect the actual rendered page when available. |

Tell the owner which count you expected and which count the page showed. Label each check passed, failed, or unverified. Record the cause when known, then repeat the check after a fix.

If the fix changes the approved definition or audience, revise the affected Phase 1 entry. Obtain approval for the new report version. Then review the revised change in Phase 2.

For a summary job, run the same window twice. Check that the totals stay the same. Simulate a late mobile sync and verify the affected window changes once. Compare the dashboard value with the approved source for the same reader and cutoff. Verify that a partial feed cannot replace a complete result with zero.

Carry the tested version, remaining issues, and recovery steps into phase 5.

If a required check fails, mark the affected version **Blocked for release**. Fix the defect and retest it. A release owner can select a narrower scope or accept a documented exception when project rules permit it.

Tell the release owner which check failed, then record their decision. Before publishing, check which changes the release includes and who can access them.

## Phase 5 · Release for user testing

Use the environment the owner designates for user validation. A release request needs a destination, version or identifiable change set, and applicable project permission. Use an already authorized destination when the project defines it.

1. Identify the tested version, affected pages, release destination, and recovery method. Include job schedules, schema compatibility, backup and the previous reader. If no release is authorized, mark it pending. A private dashboard preview can proceed independently.
2. Check repository and hosting rules. A source push can trigger a deployment.
3. Follow the authorized release procedure. Use the approved version and destination.
4. Verify which version the environment serves. Check basic availability and permitted access within the project’s testing rules.
5. Verify the first complete refresh and the access boundary. Record pending scheduled checks separately. Give the owner a short test for each changed KPI. Name the account role, the page to open, the action to take, and the expected result.
6. Record the deployment result, user feedback, and acceptance state. Record **Awaiting user validation** when the owner still needs to test.

For a Git-only request, perform the authorized repository operation. If deployment is unavailable, identify the missing permission or tool and deliver the test instructions. Report only operations you could verify.

If a release fails, use the authorized recovery procedure. For a user-reported counting bug, return to Phase 4. For a requested definition change, revise the affected Phase 1 entry and submit the new report version for approval.

After the release handoff, offer the [optional sample dashboard](phase-6.md). The owner can also request a local sample earlier or decline it.
