# Phase 6 · Offer a sample dashboard

Use the customer's key performance indicators (KPIs) to build a dashboard and an implementation guide. Run the questionnaire in the conversation. The customer does not need to install software or write code.

## Start from the findings

After the Phase 5 handoff, ask **Would you like an editable sample dashboard for these KPIs?** Wait for the answer. Use a previous clear answer.

The owner can also request a sample directly from the Phase 1 findings, supplied measures, or a saved plan. Use the latest recorded decisions, checks, and data access limits. Label a sample that uses pending definitions as a draft.

A request to build from known measures starts here. If the owner needs help choosing what to track, [start with the task](../SKILL.md#select-the-task). Use only the owner's description or permitted evidence.

A request to see the questionnaire alone stops before file creation. An audit, proposal, or verification alone stops in its own mode.

1. Read the Phase 1 register and source details, or the supplied list. Reconcile the selected rules with later decisions and test results.
2. Identify the goal, audience, permitted scope, selected rules, and available periods. Resolve unclear access before discussing private findings.
3. Summarize the results and their [sources](sources.md). Explain which measures have a repeatable calculation and which need more evidence.
4. If the customer wants to choose the settings, ask the first unanswered question below. Wait for the answer.

If the customer requests a draft with suggested settings, skip optional questions. Mark missing information **Unknown**. If access is unclear, exclude protected data and use only permitted material.

Do not repeat an answer from the review. Use the exact rule version and selection for each audience. If there are no decisions, offer a draft with pending rules.

Before writing files, check export permission for the measures, rules, and history. Check who can receive the private source details separately. Permission to view data alone does not authorize a copy.

If exports are restricted, exclude protected content from all files, including temporary input. Offer a fictional sample and a protected app plan if permitted.

## Ask 1 question at a time

If the audience, goal, or measures are missing, ask about them first. Then suggest a name and display from the findings. Explain each suggestion in 1 short sentence.

| Ask when | Question | How to suggest an answer |
| --- | --- | --- |
| No name was chosen | What would you like to call this dashboard? | Suggest a short name based on the decision. |
| No display was chosen | Would you like numbers, charts, or both? | Suggest **Both** for comparable periods or **Numbers** for a single total. |
| Audience or scope is unclear | Who should see this dashboard? | Suggest a role from the plan. Resolve any access limits before you use private data. |
| The goal is unclear | What decision should this dashboard help you make? | Name a decision supported by the selected measures. |
| More than 1 selection is possible | Which measures should appear first? | Suggest relevant measures in order. Mark any pending rules. |
| Time range is unclear | Which dates should the dashboard cover? | Suggest the latest complete period or an available series. State the time zone. |
| Intended use is unclear | Would you like a private file, a private website, or a dashboard with live data? | Suggest a private file. The other choices add setup instructions. |

**Numbers** shows the latest results. **Charts** shows trends with exact values in **Details**. **Both** shows results and trends together.

If a requested chart lacks comparable periods, explain which periods are missing. Offer a current value or a visible gap. Never invent history.

Use cards and suggested chart types unless the customer requests another layout. The customer can change these choices in the browser.

**Use suggested settings** accepts the proposed display choices. Preserve the requested project and intended use. If the customer has no preference, use a private file.

This answer does not grant access, approve a rule, or authorize a release. If the scope remains unclear, ask before including private totals.

For **edit** or **refresh**, reuse the saved choices and ask only about changes. Stop when the customer says **stop** or **quit**. Save answered questions and the next question with the review version in the private status.

On **resume**, recheck scope and evidence. Continue at the first unanswered question. Do not reuse a previous release authorization.

## Example for a subscription service

Suppose the findings include 6 months of subscription fees, ad payments, and paying subscriptions. The service owner wants to know why total collections stayed flat. The owner already selected all 3 measures.

Start with this message.

> You selected 3 measures for the service owner. I suggest **Monthly collections** because it covers both payment sources.
>
> What would you like to call the dashboard?

After the customer gives the name, ask the next question.

> You have 6 months of totals. I suggest **Both** so you can see the latest amounts and the trend.
>
> Would you like **Numbers**, **Charts**, or **Both**?

Do not ask again about the role or selection. Keep the 2 payment sources separate. If the finding concerns ad spending only, exclude ad collections.

## Build and deliver

1. Summarize the name, display, audience, selected measures, dates, and intended use.
2. Use the [file builder](dashboard.md) to create `KPI-dashboard.html` and `IMPLEMENTATION.md`. Include the source instructions for every selected rule in the guide.
3. For requested connections, tailor the guide to the discovered databases, logs, storage, and other sources. Use the [connection procedure](hosting.md).
4. Check the chosen display, exact values, and saved copy. Identify checks you could not complete.
5. Deliver each file to its permitted audience. Explain how to open, edit, and save the dashboard.
6. Record the version, scope, period, file locations, and remaining decisions in the private status.

The ZIP archive contains the skill, instructions, and examples. The customer can open the dashboard without the archive. Keep the guide and any private review material out of the deployed website.

A build request authorizes the local files only. A draft leaves rule approvals pending. Preparing a guide does not authorize changes to the app, connections, access, or hosting.
