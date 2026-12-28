# Phase 6 · Dashboard

After the Phase 5 handoff, use the owner's answer if they already gave one. Otherwise propose one view and ask **Would you like me to build this dashboard?**

## Start from the findings

For a direct dashboard request, use the Phase 1 findings, the owner's measures, or a saved plan. If the owner needs help choosing what to track, [start with the task](../SKILL.md#select-the-task).

1. Match the selected rules to the latest decisions and checks for this owner and audience.
2. Confirm which findings the owner may see before discussing private data.
3. Explain which measures the records support and which need more evidence. [Source checks](sources.md)
4. Start with the decision the reader makes most often. Suggest one primary outcome, one comparison and one signal needing action. Aim for 3 to 6 visible measures. Offer changes by name. Group extra measures by task. Changing the view does not stop collection.
5. Suggest the name, dates, audience, display and delivery path together. Ask only for missing decisions. A private file suits a snapshot. Use an existing protected app page for current results or the owner's reporting platform for an existing report. Follow [hosting](hosting.md) for connected work and [refresh](refresh.md) for dated updates.
6. Export only the authorized subset. Hidden cards remain in the file. Never use hiding for access control. Apply approved targets only. Show the last complete update and a next action for each gap.

### Use the project's style

Look for an approved Web Style System record in the permitted project. Reuse its version, typography, spacing, colors, focus states and components for integrated pages. Use the existing chart and empty-state patterns. With no approved style, use the app's accessible defaults or the bundled offline template. Keep local files self-contained. Do not import scripts or fonts into the offline file. Check narrow and wide layouts, keyboard access, readable labels and contrast. Record the style version and any departures. No companion skill is required.

For example, an owner investigating failed bookings could pin confirmed bookings, failed attempts and the last complete refresh. Put member growth on a separate view if requested. Compare like periods only. Do not infer why a count changed.

For a draft with suggested settings, skip optional questions. Mark undecided rules **Pending**. Mark missing information **Unknown**.

Use the Phase 1 inventory to find existing application views the owner can reuse. Carry forward only the measures the owner selected. If the owner declined every measure, keep the inventory in the report. Resume dashboard work when the owner selects a measure.

For a web or iOS dashboard, show the reporting period and the last complete update. Label each result with its platform and unit. Offer release or app version filters when the records support them. Keep an alert's configured trigger separate from its last known state and the measured result.

Before you calculate a result, confirm the approved source, calculation, and collection method for its rule. For a draft, show which decisions are pending. Identify how the dashboard will read the result and who may see it.

Before you write any file, confirm permission to export the rules, results, and history. Identify who may receive the source details. If export is restricted, keep protected data out of all files, including temporary inputs.

Offer a fictional sample or a protected app plan when permitted. For a questionnaire alone, show the questions and stop. A request for a review alone ends with that review.

## Ask 1 question at a time

Ask about the audience, goal, and measures first if they are unclear. Use the findings to suggest an answer. Wait for the owner before you ask the next question.

| Choice | Ask only if the answer is missing | Suggestion |
| --- | --- | --- |
| Audience | Who should see these results? | Suggest a role from the findings. Confirm what that role may see. |
| Goal | What decision will you make with these numbers? | Name a decision the measures support. |
| Measures | Which measures would you like to see? | Suggest measures with the most useful one first. Mark pending rules. |
| Name | What would you like to call the dashboard? | Suggest a short name related to the goal. |
| Display | Would you like numbers, charts, or both? | Suggest **Numbers** for 1 period. Suggest **Both** for comparable periods. |
| Dates | Which dates should it cover? | Use the latest complete period or available history. State the time zone. |
| Use | Would you like a file on your computer, a private website, or live results in your app? | Suggest a private file. For online use, confirm the environment for the guide. |

**Numbers** shows the latest values. **Charts** shows trends with exact values in **Details**. **Both** shows values and trends together.

If comparable periods are missing, offer the current value or a gap in the chart. Use cards and the suggested chart type unless the owner chooses another layout.

**Use suggested settings** accepts display choices only. Keep the requested project and intended use. If the owner gives no preference, use a private file.

For an edit or update, reuse the saved choices. On **stop** or **quit**, save the review version, answers, and next question in the private status. On **resume**, confirm current access and evidence before you continue at that question.

## Example for a subscription service

The owner selected subscription fees, ad payments, and paying subscriptions. The findings include 6 months of totals. Ask for the name first if the audience and goal are clear.

> I suggest **Monthly collections** because it includes fees and ad payments. What would you like to call the dashboard?

After the owner answers, ask the next question.

> You have 6 months of totals. **Both** shows the latest amounts and the trend. Would you like **Numbers**, **Charts**, or **Both**?

Keep subscription and ad payments separate. If the findings cover ad spending only, exclude ad collections.

## Build and deliver

1. Summarize the name, display, audience, measures, dates, and intended use.
2. Use the [file builder](dashboard.md) to create `KPI-dashboard.html` and the private guide, `IMPLEMENTATION.md`.
3. In the guide, identify the records and next check for every selected rule. Include its [ongoing feed plan](sources.md#include-the-ongoing-feed-plan) when available.
4. For requested connections, use the databases, logs, storage, or other sources the review found. [Connection instructions](hosting.md)
5. Compare the display and values with the agreed settings and source records. Open the saved copy.
6. Give each file to its permitted readers with instructions to open, edit, and save it.
7. Record the version, scope, period, file locations, remaining decisions, and incomplete checks in the private status.

The owner can open the dashboard file directly. The repository ZIP contains the skill and examples. Keep the guide and private review files out of the website.

For each plan with a **Data Source & Implementation Assessment**, include that assessment in the private guide. Keep its collection, result storage, and retrieval instructions with the matching KPI. Verify each input's cutoff before you combine results.

Tell the owner the earliest date the dashboard can show. A plan to keep 365 days cannot recover missing past records. Use the agreed retention period and the date collection began.

A build request covers local files only. Get separate permission for app changes, connections, access changes, or release. Each release needs its own authorization.
