# Phase 7 · Continual KPI monitoring

Keep the widget choices current as the app grows. **“Update my dashboard”** runs one review. For continuing checks, use the preference below. Both work with the editable sample, even when the owner skips [live setup](phase-6.md#build-a-live-dashboard-with-ai).

Do the technical work for the owner. Show what changed, what they can try and what still needs their help. Keep commands, source paths and identifiers private.

> **Update my dashboard · 100% reviewed (1 of 1)**
>
> The new Returns page shows 3 returns still waiting for a refund in the June sample. Open your dashboard page. Select **Add KPI**. Under **New suggestions**, select **Add** beside **Returns awaiting refund**. To measure the wait, we also need the approval and payment times.

## Check every page change

When the owner says **“Check for new KPIs whenever we change a page”**, save `{"pageReviews":true}` as a separate [checkpoint update](progress.md#assistant-commands) for the current project and audience. Confirm the save. Keep the existing task, pause, choices and verification as they are. Never infer ongoing consent from a single page review.

1. Check how future page work will load the skill. If the project already calls this skill, reuse that instruction. Otherwise offer this short reminder for the project's existing assistant instructions. Save it only with approval. Keep private review paths, values and names out of shared files.

   > When adding, changing or removing an app page, use web-kpi-system before handoff. Check the owner's saved page review preference and review affected KPIs if enabled. Preserve the dashboard layout.

2. On each applicable task, check the matching scope, current permissions and saved preference. When enabled, compare with the last reviewed version, including changes made outside this session. Check related records and services. Update the private list and add permitted new suggestions to a fresh copy of the latest sample. Even with no new KPIs, remove ineligible suggestions from the new copy and flag affected widgets. Keep the old file private. Recheck export rights for every card before sharing a link.
3. Save the new comparison point after the review succeeds. On failure, retain the last good copy and mark the gap. If another review was in progress, preserve its unfinished choices and return to it after the update.
4. **“Stop checking my page changes”** saves `{"pageReviews":false}`. Leave the dashboard intact. Remove only the specific project reminder when asked. A one-time review is still available.

This works during development sessions that use the skill. A saved preference alone cannot start future sessions. If the skill cannot be loaded automatically, say so and give the owner the one-time prompt. Do not install a background service, schedule runs, or connect data as part of this preference.

## Save the starting point

Use the latest [tracking list](register.md), [review checkpoint](progress.md), source plan and editable sample for the same app, environment, audience and review. Recheck permissions. Keep separate private folders outside Git for different scopes. Use a fresh path for each output. Never run code from a returned file.

1. During the initial review, map each page, action and source to its saved outcome and applicable KPI IDs. Use one stable alias for each reviewed unit. A shared source can have its own entry. Keep the names, source references and reasons in the private list.
2. With the first dashboard, save the full inventory below. Count checks already completed only when supported by that review. Resume the previous task after saving. This records the starting point without adding a new interview.
3. For an older dashboard with no inventory, reconstruct it from the last reviewed version if available. Otherwise check the current scope once. Explain that you have no prior comparison. Preserve earlier decisions and confirm any missing evidence before carrying over verification.

## Find what changed

When permitted, compare each approved source folder with its previous snapshot. Run these examples from the installed skill. The first command saves the initial list. Use the second on a later update.

```text
python -B scripts/maintenance.py scan APP_PAGES PRIVATE/pages-1.json
python -B scripts/maintenance.py scan APP_PAGES PRIVATE/pages-2.json --previous PRIVATE/pages-1.json
```

The helper compares file names and contents in the same folder, including changes you have yet to commit. It reads common source formats and skips hidden entries, links and common build and dependency folders. Review the [supported extensions](../scripts/maintenance.py) first. Use only folders you may read in full. Keep snapshots and results private. Keep the prior snapshot until the review is saved. If files are unavailable, use permitted reports, a change list or the owner's description. Say which parts you could check.

File differences are leads. Check routes, new states in existing screens, handlers, storage, jobs, reports, log sources and shared dependencies. Follow the [app review](phase-1.md#read-the-application) from each action to its saved result. Confirm a deletion or rename in the app. A missing file, failed scan or lost access alone cannot establish removal. A page with no useful new outcome can have no new KPIs.

| What changed | What to do |
| --- | --- |
| New page or action | Match by outcome, counted unit, population, time, exclusions and audience. Reuse a matching ID even if the screen uses a different name. Propose only useful additions. |
| Existing rule | Preserve the ID. Give a material change a new version. Keep past results with the old rule. Confirm the new definition before use. |
| Source, code or schedule | Trace every dependent KPI. Recheck the affected reads, coverage and calculation. Keep independent evidence. |
| Removed page | Check for another path to the outcome. Flag affected cards. Keep the decision and connection check open until the owner confirms a replacement, Skip or Later. Never delete placed cards automatically. |
| Missing records or access | Say what is missing. Use **Unknown** or **Late data**. Ask for the smallest next action. |

## Save the review

Use [progress.py](progress.md#assistant-commands) with the current revision. Send one **complete** inventory for this scope. Keep unchanged entries. Where coverage is partial, retain the known entries and keep affected checks open. If you cannot establish the scope, pause before replacing the inventory. Save the full definitions in the register.

This fictional example adds a Returns page to Orders. The Returns page reuses the paid orders KPI and has 2 proposals. These are separate updates.

```jsonl
{"phase":7,"inventory":{"orders":{"version":"1","rules":{"O1":"1"}}},"checks":{"orders":true}}
{"phase":7,"inventory":{"orders":{"version":"1","rules":{"O1":"1"}},"returns":{"version":"1","rules":{"O1":"1","R1":"1","R2":"1"}}}}
{"checks":{"returns":true}}
```

- Use stable aliases and the exact current rule versions from the private list. Use an empty `rules` object for a page without measures. Change an entry's `version` when its evidence changes. Only omit retired entries after checking the replacement path. Keep all pages that use a rule on the same version.
- Read `changes` for the affected entries. A new page can reuse a verified rule. A changed or removed dependency reopens its affected connection checks. Reset affected work, test and release checks using the [progress procedure](progress.md). A changed selection needs a revised plan.
- Check each entry after tracing the evidence, recording affected rules and gaps, and checking the reader's access. Save after each check. A documented missing timestamp can finish a page review while the measurement stays **Unknown**. An uninspected page remains incomplete.
- On resume, read the saved state first. Continue the open checks. Send a new inventory only for another comparison. With nothing new, say “No changes to review.” Keep the dashboard as it is. Never show 100% for an empty list.

## Update the sample

Start with the latest permitted **fictional** copy. Reconcile its labels, notes, pages, hidden items and custom proposals against the private list. Review every field for export, including the existing copy. The file cannot grant access, approve a rule or verify a result. If access has changed, prepare a sanitized copy for that audience first. Keep the previous file private.

Prepare a private plan from the register. Use the current checkpoint revision, the exact sample scope, audience, period and cutoff, and an explicit `permitted` map for **every** exportable ID and version. Include only open, reviewed proposals in `suggestions`. Supply the app page as `category` and a short reason as `action`. Here is a fictional example for an existing sample with one Orders card.

```json
{
  "reviewScope": "SCOPE",
  "revision": 3,
  "scope": "Shop",
  "audience": "Owner",
  "period": "June 2026",
  "asOf": "June 30 UTC",
  "permitted": {"O1":"1","R1":"1","R2":"1"},
  "suggestions": [
    {"id":"R1","version":"1","category":"Returns","name":"Returns awaiting refund","unit":"returns","rule":"Count approved returns still due a refund at month end.","source":"No opening balance. Seven approved and four paid in full. Three match the open list.","action":"See how many returns still need a refund.","value":"3","check":"Match"},
    {"id":"R2","version":"1","category":"Returns","name":"Average time to refund","unit":"hours","rule":"Average hours from approval to full refund for returns paid this month.","source":"Approval and payment times are missing.","action":"Check how long customers wait."}
  ]
}
```

```text
python -B scripts/maintenance.py sample PRIVATE_DIR SCOPE CURRENT.html PLAN.json UPDATED.html
```

Set `reviewScope` to the private scope alias passed as `SCOPE`. The helper reads JSON data only, uses the bundled template and writes a separate sample. It keeps an existing card once and rejects duplicate proposals in the plan. It excludes skipped, deferred and restricted suggestions. An unplaced chosen KPI stays available in the library. A sample check of **Match** with an example number means **Ready to try**. Missing evidence defaults to **Unknown** and **Needs setup**. Never treat either label as live verification.

Check the returned list of additions and any `reviewPlaced` cards before delivery. Explain stale or removed rules, ask what to keep and preserve prior choices. Confirm the sample on a narrow screen. Try **Add page → Add KPI → New suggestions → Add**, save a test copy and reopen it. Keep test edits out of the handoff. If the owner has no sample, [build one](phase-6.md#build-the-sample) from permitted content. Regenerate a matching private source guide if requested.

If the owner chooses a new measure for real use, [confirm the rule](review.md), update the plan, implement and test the authorized changes, then [verify the connection](phase-6.md#verify-and-hand-over). Get separate approvals for access, release and hosting. Report the live count separately. Leave the existing dashboard untouched until the owner chooses the change.

## Check my dashboard

Use this request to check existing numbers. A refresh alone loads totals. A check also tests whether the results agree with independent evidence.

1. Match each requested card to its approved version, audience, period and source. Check freshness and completeness. Keep the existing layout and choices.
2. With permission, refresh and compare with the [original records](investigation.md#check-a-kpi). Check shared sources once and verify each result independently. A sample proves only the example.
3. Save phase 6 connection status for affected chosen numbers. Move a failed or stale check to waiting or blocked. Say which number needs help, what is missing and what the owner can do. Report the verified count for its actual scope. Keep a limited check separate from an overall claim.
