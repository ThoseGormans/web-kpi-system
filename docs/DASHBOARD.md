# Create and edit a dashboard

[Overview](../README.md) · [Start your first review](BEGINNERS-GUIDE.md#start-the-guided-review) · [Worked example](EXAMPLE.md)

To [plan your first dashboard](#create-your-own-dashboard), ask the assistant to identify the main tasks in your site or app. It suggests key performance indicators (KPIs) for those tasks.

Your dashboard is a private file that shows results for the period you choose. You can edit it offline in your browser without installing the skill or signing in to your app. The values do not update automatically.

![The Alder Repairs dashboard shows 3 measures, suggested actions, and the Edit dashboard and Save a copy buttons.](dashboard-preview.png)

## Try the example

Use the repository ZIP for the complete skill and examples. If you already have `KPI-dashboard.html`, open that file directly.

1. On the [repository page](https://github.com/ThoseGormans/web-kpi-system), select **Code → Download ZIP**.
2. Extract the ZIP file.
3. In the extracted folder, open **skills → web-kpi-system → assets**.
4. Double-click **dashboard.html**.

If you see code, use **Open with** to select your browser. Open only files from a trusted source.

The fictional Alder Repairs dashboard shows 3 measures for May 4, 2026. All times use Coordinated Universal Time (UTC).

| Measure | Value | What the value means |
| --- | ---: | --- |
| W2 | 2 | The service saved 2 new requests that day. |
| W1 | 6 | The website report counted 6 event records. They represent 5 button presses. |
| S1 | 1 | Of the tasks with a press that day, 1 still had no saved request at 00:10 on May 5. |

Open **Details** for a measure. Check the original rule, value, source, approval status, and verification result.

**Match** means the result agrees with the evidence checked. **Difference** means the numbers disagree or the rule measures the wrong thing. **Unverified** means the evidence is incomplete.

**Pending** means you have not selected that rule. You can try a dashboard before you make a decision.

## Create your own dashboard

If you have no KPI list, start with a [phase 1 review](BEGINNERS-GUIDE.md#start-the-guided-review). If you want a sample alongside your review, request both.

> I built a booking site on my own. I want to know if visitors can finish a booking. Use only the local code and test records.
>
> Give me the phase 1 findings and suggested KPIs. Build a private sample from them and keep app changes as drafts.

[Phase 1](BEGINNERS-GUIDE.md#read-your-phase-1-findings) gives you a private illustrated report, `KPI-FINDINGS.pdf`, and the current `KPI-REGISTER.md`. These files include current tracking and proposed KPIs by page, with definitions, sources, and implementation steps. See the [fictional booking report](../examples/booking-findings.pdf).

Your site might save confirmed bookings without recording booking attempts. With complete booking records, you can count each confirmed booking once. Without a reliable count of attempts, the percentage that succeed stays **Unknown**.

Phase 6 asks whether you want a sample dashboard. You can also request this sample directly from a saved review or KPI list.

> Create an editable dashboard from my KPIs.

The assistant uses the findings to suggest settings. It skips the choices you already made. It asks 1 question at a time about any remaining choices.

| Choice | What to tell the assistant |
| --- | --- |
| Name | Give the dashboard a title that describes the decision. |
| Display | Choose **Numbers**, **Charts**, or **Both**. |
| Role and goal | Say who can see the results. For example, “Only me. I need to decide whether to investigate booking failures.” |
| Measures | Choose from the suggestions or list your own KPIs. Put the most useful one first. |
| Periods | Specify the dates, time zone, and earlier periods to compare. |
| Intended use | Choose a local copy, a private website, or a live app screen. For online use, name the environment. |

For a local copy with the recommended display, say **Use suggested settings**. This choice does not approve any counting rule. Share only permitted totals.

> Create a local dashboard called Daily repairs for the dispatcher. Choose Numbers. Use only my totals for May 4, 2026, UTC.
>
> Show 12 new requests first, then 9 completed repairs. Count each saved request or completed repair once. Leave both rules open for review.

Open `KPI-dashboard.html` in your browser. Read `IMPLEMENTATION.md` to see how to check and update each KPI. Keep both files private.

Even offline, the guide includes the available source evidence and any gaps. **Details** shows a short source description. See the [inventory example](../examples/inventory-guide.md) for the checks behind each number.

For a private website or a live app screen, the assistant prepares setup instructions. You authorize the connection and release separately. See the [implementation guide](IMPLEMENTATION.md).

## Compare periods with a chart

For each chart, supply results for 2 to 12 comparable periods in date order. Use the same counting rule, unit, and filters throughout.

> Chart the monthly totals from my report. Use bars for new requests. Leave a gap for each missing month.

The labels show the first and last periods. Select the chart to open **Details** and see all the original periods and values.

Each chart includes 0 on its scale. Scales can differ, so check the values before you compare charts.

**Latest** gives the check result for the last period. Open **Details** to see the source and any limits on earlier checks.

The chart leaves a gap for each missing value. It never replaces a missing value with 0.

The [store and service examples](CHART-EXAMPLES.md) compare monthly results from January to June 2026. Both use fictional data.

## Edit and save a copy

1. Select **Edit dashboard**.
2. Choose your changes from the table below.
3. Select **Apply changes** to see the result or **Cancel** to discard these edits.
4. Select **Save a copy** to download `KPI-dashboard.html`.
5. Open the downloaded file to check your changes.
6. If the changes are correct, select **I checked my copy** in the original window.

**Save before you close or reload the page.** If you cannot find the new file, select **Save a copy** again. Choose a new name if your browser asks to replace an existing file.

| Control | What you can change |
| --- | --- |
| **Dashboard title** | Name the dashboard. |
| **Layout** | Choose **Cards** or **Rows**. |
| **Display** | Choose **Numbers**, **Charts**, or **Both** for the whole dashboard. |
| **Chart** | Choose **Bars** or **Line** for a measure with several periods. Choose **None** to hide the chart. |
| **Display label** | Change the name shown for a measure. |
| **Note** | Add a reminder, such as “Check for late requests.” |
| **My value** | Enter an optional number for the same period. Clear the field to restore the original value. |
| **Show** | Clear the box to hide a measure. |
| **Move up** or **Move down** | Change the order of the measures. |

**Numbers** hides the charts and keeps their history. **Charts** shows the graph first. **Both** shows the latest value with the graph.

If a measure has no chart, the dashboard shows its value or data status. Open **Details** for exact values from all available periods.

**My value** remains **Unverified** and temporarily hides the chart for that measure. Enter a number such as `2.5` without a unit. If the measure shows **No eligible records**, you cannot enter a number.

Leave at least 1 measure visible. **Each download includes hidden measures and their full history.** Keep each copy private.

## Update the dashboard

Check that you have permission to share the entire file with the assistant. Provide your saved copy and the permitted totals for the new period.

> Refresh my saved dashboard for the period shown in the attached totals. Keep my display, title, layout, chart choices, labels, relevant notes, order, and hidden measures. Do not carry my manual values into the new period.

To add or remove a measure, ask the assistant in chat. To change a rule, ask for a [guided review](BEGINNERS-GUIDE.md#start-the-guided-review).

Creating or editing a dashboard does not approve a rule, change your app, or publish the file.
