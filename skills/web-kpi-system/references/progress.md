# Save progress and continue

The assistant runs this procedure. Keep phase numbers, commands and identifiers out of the owner's conversation.

## What the owner sees

Give the current task and progress in one line. Follow with the next action or question.

> **Choose · 60% reviewed (6 of 10)**
>
> Should we count customers who ordered again this month?

> **Put it to work · Check dashboard connections · 50% verified (2 of 4)**
>
> I need your help to confirm who can see the sales figures.

Use the helper's `owner` text for ordinary updates. When the owner asks for a recap or you hand off the review, include the `breakdown` if present. Mention saved choices only once. Keep other output private. When resuming, give the saved position and the next question in the owner's words. A progress inquiry reads the checkpoint without changing it.

At 100% reviewed, mention any decisions saved for later. Offer to return to one by name. Do not automatically ask deferred questions again or imply that all measures were approved. For setup, prioritize work that can proceed. If only blocked connections remain, ask for the first missing action.

For each phase, divide completed units by all applicable units and round down to a whole percent.
Use **No items** for an empty list and **Still counting** for an unknown total. Neither means 100%.
Label each new task when its count starts over. Explain changes to the total.

| Internal phase | Owner's task | Units to count |
| --- | --- | --- |
| 1 | Discover | Agreed checks, such as main tasks, available records and summary |
| 2 | Choose | All proposed rules reviewed, including Later and Skip |
| 3 | Put it to work · Make changes | Approved local plan actions completed |
| 4 | Put it to work · Check results | Required checks passed |
| 5 | Put it to work · Release | Required release steps verified for the authorized version and destination |
| 6 | Put it to work · Check dashboard connections | Verified connections out of all chosen measures |
| 7 | Update my dashboard | Reviewed changes out of all affected pages, actions or sources in the [maintenance review](phase-7.md#save-the-review) |

Report **Later** separately even at 100% reviewed. An explanation or requested change leaves a decision open.
Keep unsuccessful, blocked and cancelled tasks out of the completed count. Say what remains.
Report skipped phases as inapplicable. Never infer access, approval, release or readiness from a percentage.

For [grouped choices](starter.md), show the initial count of distinct proposals from the private list. Save the exact options and reply there. Enter rules in the checkpoint once the scope is known. Explain any change in total. Track chosen rules and explicit decisions. Keep proposals outside the selected set in the private list, without counting them as skipped. A group choice leaves incomplete definitions open. If scope narrows after recording rules, use a fresh scoped checkpoint and carry forward only the decisions that still apply. Preserve the earlier history.

Adding a card in the sample leaves the saved decision unchanged. Count each chosen rule once across all pages, including hidden cards. Exclude unchosen suggestions.

Keep these counts separate. Several numbers can use the same source. Check each result independently.

| What the owner sees | What it counts |
| --- | --- |
| **Setup questions** | The 4 topics reviewed in the [offline setup](phase-6.md#ask-1-question-at-a-time). A saved plan can still contain unresolved choices. |
| **Totals match** | The share of numbers that match independent comparisons in the [connected view](connected.md#server-contract). |
| **Check dashboard connections** | Chosen numbers with a successful protected read, refresh and independent match for the requested scope. |

For example, 2 selected numbers can use 1 report. If 1 result matches after refresh and the other is missing, report **50% verified (1 of 2)**. Name the missing number and the next check.

## Automatic checkpoints

1. Use the authorized private review folder outside Git. Look for an existing review there before starting over. Offer a direct private link to the [tracking list](register.md) and keep its location with the handoff. If several reviews match, ask which one to continue.
2. Choose a dedicated checkpoint directory and stable scope alias for the app, environment, audience and review.
3. Read the latest checkpoint before continuing. Compare it with the private list and [decision log](review.md#record-the-answer).
4. Save after each decision, changed rule, completed check, phase change or pause. Use the returned revision for the next save.
5. Translate the first incomplete item (`next`) to the owner's words. Continue independent work around blocked items. Respect a stop.

The private decision log and evidence govern. Checkpoints index them for resuming.
Keep one scope per directory. A changed audience or environment needs a separate scope and checks.
Use short aliases with letters, digits, dots, underscores or hyphens. Start with a letter or digit.
Never store names, customer data, raw evidence, secrets or access details in checkpoints.

If saving fails, reread the latest revision. Resolve conflicts against the log before updating.
Do not overwrite the history, restart silently or claim success. If private storage or Python is unavailable,
give the owner a short recap with decisions, remaining items and the next question to resume from.

## Assistant commands

From the skill folder, run `python scripts/progress.py PRIVATE_DIR SCOPE` to read.
To save, use `python scripts/progress.py PRIVATE_DIR SCOPE --save N` with one JSON object on standard input.
Start a new review at revision 0. Each success returns the full state and next revision number.
Use a private local filesystem. Each revision adds a new file.

These fictional updates illustrate separate calls in sequence.

```jsonl
{"phase":1,"checks":{"tasks":true,"records":false,"summary":false}}
{"checks":{"records":true,"summary":true},"rules":{"O1":"1","C1":"1"}}
{"phase":2,"decisions":{"O1":"yes"}}
{"decisions":{"C1":"later"},"paused":true}
{"phase":3,"checks":{"orders":false}}
{"checks":{"orders":true}}
{"phase":4,"checks":{"orders":true,"access":true}}
{"phase":5,"checks":{"release":true,"availability":true}}
{"phase":6,"connections":{"O1":"connected"}}
{"connections":{"O1":"verified"}}
{"phase":7,"inventory":{"orders":{"version":"1","rules":{"O1":"1","C1":"1"}}},"checks":{"orders":true}}
{"inventory":{"orders":{"version":"1","rules":{"O1":"1","C1":"1"}},"returns":{"version":"1","rules":{"R1":"1"}}}}
{"checks":{"returns":true}}
```

Use only phases in scope. Complete each real check before marking it true.
List all applicable checks at task start, then send only changes. A save resumes unless `paused` is true.
For a pause during an open choice, save `{"paused":true}`. Read before taking the next authorized action.

- In phase 7, send the full `inventory` once per comparison. Save only `checks` or `paused` to continue. The helper keeps unfinished checks, records removed entries and reports **No changes to review** for an empty comparison. A completed review can still have unverified connections.
- For [continual monitoring](phase-7.md#check-every-page-change), save `{"pageReviews":true}` or `{"pageReviews":false}` alone at the latest revision. The default for new and older reviews is off. This preference preserves progress and pause state. It grants no access or publication rights. Use the returned revision for the next save.
- The inventory maps each page, action or source alias to its evidence `version` and a `rules` map. Keep the current versions consistent across entries. Reconcile conflicts with the register. A changed source reopens dependent connections, shared checks and affected work. For independent checks use the KPI alias as the check key when possible. Removed proposals leave the active choice count. A chosen number stays on the connection list until its owner resolves it.
- `rules` maps the stable ID to its version. Send new or changed entries in phase 1 or 2. Maintenance also records them from the reviewed inventory.
  A changed version reopens the affected decision and removes its prior connection. Maintenance keeps Skip and Later until the owner reopens them.
  If the selected set changes, rebuild the phase 3–5 checklists from the revised plan. Carry over valid evidence.
- `decisions` records `yes`, `later`, `skip` or `open` against the current version. Check the exact version first.
  Never reuse a version for a revised rule. Omitted entries remain unchanged.
- In phase 2, use `{"focus":"C1"}` when the owner asks to jump to an open or deferred question. Save before showing it. A pause or explanation keeps that position. An answer returns to the next open question. To change a settled decision, confirm which rule to reopen before recording `open`.
- `connections` starts each chosen measure at `waiting`. Use `connected` after a protected read succeeds.
  Use `verified` only after the [dashboard checks](phase-6.md) pass against independent evidence, including refresh.
  Return to `blocked` or `waiting` if verification lapses. A document or offline copy cannot verify a connection.

When a source, implementation or release version changes, identify the affected checks before reporting progress. Reset those checks to false and their connections to waiting in the applicable phases. Keep other evidence only when it still applies. Restore the active task after recording these changes. Recheck before reporting completion.
