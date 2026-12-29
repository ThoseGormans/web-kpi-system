# Why does the website show 6 new requests and the app show 2?

[Web KPI System](../README.md) · [All examples](EXAMPLES.md) · [Try this dashboard](#try-the-offline-dashboard)

**Plan for 2 repair requests.** Both are on the repair list.

People pressed **Send request** 5 times. The website counted 1 press twice. The app counts saved jobs. The two screens use the same label for different things.

[![Alder Repairs shows two saved requests, six website entries and one task to check.](dashboard-preview.png)](#try-the-offline-dashboard)

This example uses fictional records from Alder Repairs, build 18. The review covers 1 workspace on May 4, 2026, in Coordinated Universal Time (UTC). All decisions remain open.

## What should the manager do?

Check who can take the 2 jobs. Then check whether the missing request arrived later.

At 00:10 the next day, 1 task still had no saved request. The records do not explain why.

> **Should the website count saved requests for the daily staffing report?**

A choice here defines the count. The manager still controls changes to the website.

<details>
<summary>How the assistant checked the numbers</summary>

### Tracking list · Version 1

Residents can start a draft on the website and send it from the mobile app. Each daily report includes activity from the website and the app. The service saves at most 1 request per task.

| Category | Measure | Counting rule | Evidence |
| --- | --- | --- | --- |
| Workload | W1 · Website · **New requests** | Count every stored `send_pressed` row by `occurred_at`. | Existing rule. Report and independent count both give 6. |
| Workload | W2 · Mobile app · **New requests** | Count each saved request once by `created_at`. | Existing rule. Report and independent count both give 2. |
| Submission support | S1 · **Tasks without a saved request** | Count distinct tasks with a press that day and no saved request by the cutoff. | Proposed rule. The files support the calculation. |
| Resolution | R1 · **Time to resolve** | Unknown | The reviewer saw the menu label but could not open the report. |

## Check both rules on the same source data

The [walkthrough and queries](../tests/repairs/review.md) supply the report values and rules. The table groups [events](../tests/repairs/events.csv) and [saved requests](../tests/repairs/requests.csv) by the shared task identifier.

Both clients record button presses. A press alone cannot confirm a save. Each press has a distinct `event_id`.

The records end at 00:10 UTC on May 5.

| Draft history | W1 · Event rows | Distinct presses | W2 · Requests saved on May 4 |
| --- | ---: | ---: | ---: |
| 2 presses for the same draft | 2 | 2 | 1 |
| No saved request by the cutoff | 1 | 1 | 0 |
| Website draft sent from the app. The same event appears twice. | 2 | 1 | 1 |
| Draft discarded before submission | 0 | 0 | 0 |
| Request saved at midnight on May 5 | 1 | 1 | 0 |
| **Total** | **6** | **5** | **2** |

The 5 presses came from 4 tasks. At the end of May 4, **4 − 2 = 2 tasks** had no saved request. By May 5 at 00:10, **4 − 3 = 1 task** still had no saved request.

</details>

## Proposed dashboard

| Who reviews it | What to show | Next action |
| --- | --- | --- |
| Manager · Daily | W2 · **New requests** · 2 requests on May 4 | Compare incoming work with available staff before assigning more people. |
| Support · Daily | S1 · **Tasks without a saved request** · 1 task as of May 5 at 00:10 | Check for a later save before investigating a possible delay. |

If the owner chooses both measures, connect them to the approved records. Confirm access for each audience before showing results.

Show the workspace, date and last update. Refresh the figures when the reader opens the page.

The assistant helps the owner compare each total with the records. This example ends before the owner chooses the rules or authorizes changes.

<details>
<summary>Proposed change for the website</summary>

**Draft implementation prompt for W2**

> When the owner authorizes local edits for W2 version 1, update the daily count at `/reports/requests`. Use saved requests for the manager’s workspace and selected day.
>
> Apply the workspace filter on the server. Count each stored request once by its creation time. Use the approved time zone.
>
> Expect 2 on May 4 for the supplied records. Check the mobile report for the same day. Keep the press count available for the submission review.

Check the daily cutoff, repeated messages and access from another workspace. A release needs separate authorization.

</details>

## Try the offline dashboard

1. If you need the example files, follow the [download instructions](DASHBOARD.md#try-the-example).
2. In the extracted folder, open `skills/web-kpi-system/assets/dashboard.html` in your browser.
3. Compare **Details** for W2 and W1.

The example shows W2 (2 saved requests), W1 (6 event rows for comparison), and S1 (1 task). Approval remains pending for all 3 measures. The file contains only fictional data and does not refresh the counts.

<a id="phase-5--build-the-dashboard"></a>

### Make your own copy

You can ask for a local draft from the fictional records while the [website decision](#pending-decision-d-01) remains open.

> Make a draft for the manager called “How many requests came in?” Show new requests first. Then show the website report and the missing request. Use Numbers.
>
> Use only the fictional May 4 records and the May 5 cutoff from this example. Keep all decisions open.

The example covers only 1 day, so **Numbers** fits the evidence. The assistant uses the choices in your request and asks about each remaining choice separately.

Open `KPI-dashboard.html` to check the result. Read the private `IMPLEMENTATION.md` for local instructions. The draft does not change the app.

## When the repair shop changes its form

> Check my dashboard. The new form lets a customer try again. Can a second press add another job to the staffing total?

Ask the assistant to [review the change](MAINTENANCE.md) against the saved requests. If a second press saves the same request, it still counts once under W2. If each press creates a separate request, the manager needs to check for duplicate jobs.

The manager can [include this check whenever the form changes](MAINTENANCE.md#check-every-page-change). Before connecting a staffing widget, confirm which saved requests represent separate jobs.

## Findings review

**High · Open.** The website rule overstates incoming work by 4 requests. Both queries match the supplied report values.

The records do not explain why 1 task still lacks a saved request. Live behavior, support permissions, and resolution times remain unverified.

I checked sentence length and the terms from the app. I did not check every word in the Simplified Technical English (STE) dictionary. STE conformance unverified.

## Pending decision D-01

| Daily staffing report | Current rule | Proposed rule W2 · Version 1 |
| --- | ---: | ---: |
| Website | 6 event rows | 2 saved requests |
| Mobile app | 2 saved requests | 2 saved requests |

Include midnight at the start of the selected UTC day. Exclude midnight at the start of the next day. Recalculate earlier website totals with W2 or mark the rule change on the chart.

**Should the website count saved requests for staffing?** The app already counts them this way.

You can keep the current count, ask for a change or decide later.

Approving this plan schedules a change to the website and a check of the mobile report. Editing the website requires authorization for that local change.

[Back to Web KPI System](../README.md)
