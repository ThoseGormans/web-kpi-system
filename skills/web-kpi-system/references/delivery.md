# Implement and check an approved KPI change

Start with the Phase 2 decisions and the [short implementation plan](review.md#short-implementation-plan). Keep declined and deferred KPIs out of the implementation work. A sample edit or [saved setup choice](hosting.md#use-the-owners-setup-choices) cannot approve a change.

Each approved plan row can serve as a prompt. Include the KPI ID and rule version, source, smallest change, and acceptance check. Add a page or service only if the change affects it.

## Phase 3 · Implement locally

When a [maintenance review](phase-7.md) identifies a new outcome, limit implementation to approved changes. Reuse working reads and verify that the new rule leaves earlier totals and access checks intact.

Use the [approved collection and storage design](data-plan.md#implement-and-prove-the-path) for the changes, validation and any authorized release.

Show **Put it to work · Make changes** and the [task percentage](progress.md). Include authorized dashboard reads and display changes in the same plan. Prepare local setup while the owner handles missing access. Follow the [dashboard procedure](phase-6.md) for each selected rule.

Check that the authorization covers the proposed local change. Reuse existing records, logs, helpers and approved services. Preserve authentication, access checks, and separation of customer records. Keep credentials and customer data out of artifacts.

Trace the outcome to the source that records it. Apply the smallest approved change. For event counts, test how the source handles retries. If collection begins today, mark earlier unsupported periods **Unknown**.

When a count is wrong, trace the cause locally. Check related record formats, the code that writes them, and the calculation that reads them. Group related in-scope fixes. Test them together before considering a release. If a required source or permission is unavailable, record what it blocks and continue independent authorized work.

Separate feature defects from measurement defects. A backup count may need a completion event. A failed backup or restore needs its own repair decision. Record the finding and the limit on the count. Leave the feature repair outside the KPI change.

## Phase 4 · Validate locally and fix bugs

For a summary job, run the same window twice. Ensure the totals stay the same. Simulate a late mobile sync and verify that the affected window changes once. Compare the dashboard value with the approved source for the same reader and cutoff. Verify that a partial feed cannot replace a complete result with zero.

Show **Put it to work · Check results**. Count [passed checks](progress.md#what-the-owner-sees) against the planned checks. Flag failed checks separately and keep unresolved checks open.

Run the plan's acceptance check and the project's required local checks. Match additional tests and independent review to the risks of the change. For example, check duplicate events when retries occur. Check customer isolation when a read changes.

Compare the result with an independent count from suitable, permitted source records for the same scope and period. Record the expected and observed counts, rule and app versions, and evidence coverage. Keep credential values, record contents and customer identifiers out of test reports.

A fixture can verify a calculation. A storage readback can verify that a value was saved. Two **Unknown** results leave the measurement unverified. Claim a verified live result only when an authorized check against suitable live source evidence supports it. Without that evidence, report the local checks and the remaining gap.

Retest confirmed in-scope defects locally. Record any failed required check as a release blocker. Follow the project's exception process if it has one. A change to a definition or the approved audience goes back to the [affected decision](review.md#record-the-answer).

## Phase 5 · Release for user testing

Identify affected pages, job schedules, schema compatibility, backup, previous reader and recovery method. For an authorized release, verify the first complete refresh and the access boundary. Record pending scheduled checks separately. A permitted private sample can proceed while release is pending.

Show **Put it to work · Release**. Report a waiting release as waiting. When testing is possible, explain how to open the dashboard and [check the connections](phase-6.md#verify-and-hand-over). A release never proves the totals are correct.

Use the project's release rules. Verify the destination, tested change set, and current release authorization. Local implementation approval alone gives no release authority. For a Git-only request, check for automatic deployment effects before acting.

Use the existing authorized release procedure and destination. Verify the deployed version and basic availability within the permitted checks. Give the owner one practical test per changed KPI or shared change. Record release status and owner acceptance separately.

If a release fails, follow the project's authorized recovery procedure. Investigate locally before another attempt. Record the failure and any remaining gaps. Further release attempts need the authorization required by that project.
