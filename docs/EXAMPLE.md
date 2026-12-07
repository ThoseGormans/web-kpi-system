# Why does the website show 6 new requests and the app show 2?

**I recommend 2 for the daily staffing review.** The service saved 2 new repair requests. The website counted 6 event records for presses of **Send request**.

This example uses fictional records from Alder Repairs, build 18. The review covers 1 workspace on May 4, 2026, in Coordinated Universal Time (UTC). All decisions remain open.

## Key performance indicator (KPI) register · Version 1

Residents can start a draft on the website and send it from the mobile app. Both daily reports include both clients. The service saves at most 1 request per task.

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

## Proposed dashboard

| Who reviews it | What to show | Next action |
| --- | --- | --- |
| Manager · Daily | W2 · **New requests** · 2 requests on May 4 | Compare incoming work with available staff before assigning more people. |
| Support · Daily | S1 · **Tasks without a saved request** · 1 task as of May 5 at 00:10 | Check for a later save before investigating a possible delay. |

For a future app report, refresh both counts when the user opens it. Show the workspace, date, and cutoff. The owner has approved no targets.

## Try the offline dashboard

1. If you need the example files, follow the [download instructions](DASHBOARD.md#try-the-example).
2. In the extracted folder, open `skills/web-kpi-system/assets/dashboard.html` in your browser.
3. Compare **Details** for W2 and W1.

The example shows W2 (2 saved requests), W1 (6 event rows for comparison), and S1 (1 task). Approval remains pending for all 3 measures. The file contains only fictional data and does not refresh the counts.

### Phase 5 · Build the dashboard

After phase 4, choose **Build now** or **Finish with the plan**. You can also request a local draft while decision D-01 remains open.

> Build a local draft called Daily staffing review for the manager. Show W2 first, then W1 and S1. Use Numbers.
>
> Use only the fictional May 4 records and the May 5 cutoff from this example. Keep all decisions open.

The example covers only 1 day, so **Numbers** fits the evidence. The assistant skips the choices in your request and asks about any remaining choice separately.

Open `KPI-dashboard.html` to check the result. Read the private `IMPLEMENTATION.md` for local instructions. The draft does not change the app.

## Findings review

**High · Open.** The website rule overstates incoming work by 4 requests. Both queries match the supplied report values.

The records do not explain why 1 task still lacks a saved request. Live behavior, support permissions, and resolution times remain unverified.

I checked sentence length and source terms. The full Simplified Technical English (STE) dictionary check is incomplete. STE conformance unverified.

## Pending decision D-01

| Daily staffing report | Current rule | Proposed rule W2 · Version 1 |
| --- | ---: | ---: |
| Website | 6 event rows | 2 saved requests |
| Mobile app | 2 saved requests | 2 saved requests |

Include midnight at the start of the selected UTC day. Exclude midnight at the start of the next day. Recalculate earlier website totals with W2 or mark the rule change on the chart.

**Will you approve W2 for both staffing reports?**

You can also keep the current rules, request a revision, defer the decision, or reject W2.

Approval covers only the staffing definition. The support measure and the full plan remain open. Application changes require separate authorization.

[Back to Web KPI System](../README.md)
