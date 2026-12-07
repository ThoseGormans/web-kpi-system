# Create and edit a dashboard

[Overview](../README.md) · [Start your first review](BEGINNERS-GUIDE.md#start-the-guided-review) · [Worked example](EXAMPLE.md)

Open the dashboard in your browser to see your key performance indicators (KPIs) together. You can change the display and save a private copy.

![The Alder Repairs dashboard shows 3 measures, their results, and the edit and save buttons.](dashboard-preview.png)

## Try the example

If you have `KPI-dashboard.html`, double-click it. To try the fictional repair dashboard, use these steps.

1. On the [repository page](https://github.com/ThoseGormans/web-kpi-system), select **Code → Download ZIP**.
2. Extract the ZIP file.
3. Open **skills → web-kpi-system → assets**.
4. Double-click **dashboard.html**.

If you see code, use **Open with** to select your browser.

The fictional Alder Repairs dashboard shows 3 results for May 4, 2026. All times use Coordinated Universal Time (UTC).

| Measure | Result | What it tells you |
| --- | ---: | --- |
| W2 · New requests | 2 | The service saved 2 new requests that day. |
| W1 · Send request events | 6 | The website report counted 6 records from 5 button presses. |
| S1 · Tasks without a saved request | 1 | Of the tasks with a press that day, 1 still had no saved request at 00:10 on May 5. |

Select **Details** for a measure to see its rule, source, and check result.

| Label | Meaning |
| --- | --- |
| **Match** | The result agrees with the records in the review. |
| **Difference** | The records show another result, or the rule counts the wrong thing. |
| **Unverified** | The review needs more evidence to confirm the result. |
| **Pending** | The owner still needs to choose a rule. |

## Create your own dashboard

In Phase 6, the assistant offers an optional dashboard. You can also ask for one from your [Phase 1 findings](BEGINNERS-GUIDE.md#read-your-phase-1-findings) or your own KPI list.

> Create an editable dashboard from my KPI findings. Suggest a title and a display.

If you need help choosing measures, start with [Phase 1](BEGINNERS-GUIDE.md#start-the-guided-review).

> I built a booking site. Which numbers would tell me if visitors can finish a booking? Use my local code and test records.

For each selected KPI, the Phase 1 PDF and register name the page and the source or missing records. Use those definitions for your dashboard once you approve them in the guided review. [Fictional booking report](../examples/booking-findings.pdf)

The assistant reuses your answers and asks about the remaining choices 1 at a time.

| Choice | Example answer |
| --- | --- |
| Name | Daily repairs |
| Display | Numbers, Charts, or Both |
| Who can see it | Only the dispatcher |
| Decision | Do I need more staff today? |
| Measures | Show new requests first, then completed repairs. |
| Dates | May 4, 2026, UTC |
| Where to use it | On my computer. For a website or live app, name the environment. |

Say **Use suggested settings** to accept the display choices. Rule approval is a separate decision.

Open `KPI-dashboard.html` to see your results. Read `IMPLEMENTATION.md` to find the source for each result. Keep both files private.

For a private website or live app, the assistant prepares setup instructions. You authorize connections and release separately. [Implementation guide](IMPLEMENTATION.md)

## Compare periods with a chart

Use 2 to 12 comparable periods in date order. Keep the same rule, unit, and filters for all periods.

> Use bars to show monthly orders. Leave a gap for each missing month.

Select a chart to see all periods and exact values in **Details**. **Latest** shows the check for the last period. The chart leaves a gap when a value is missing.

Each chart's scale includes 0. Check the scale before comparing it with another chart. [Store and service examples](CHART-EXAMPLES.md)

## Edit and save a copy

1. Select **Edit dashboard**.
2. Make your changes.
3. Select **Apply changes** to see the result.
4. Select **Save a copy** before you close the page.
5. Open the downloaded file to see your edits.
6. If the copy is correct, select **I checked my copy** in the original window.

Use **Cancel** to discard edits before you apply them. If your browser asks to replace a file, choose a new name to keep both copies.

| Control | What it does |
| --- | --- |
| **Dashboard title**, **Display label**, **Note** | Change the title, rename a measure, or add a reminder. |
| **Layout** | Arrange measures as **Cards** or **Rows**. |
| **Display** | Choose **Numbers** for values, **Charts** for trends, or **Both**. |
| **Chart** | Choose **Bars**, **Line**, or **None**. Exact values stay in **Details**. |
| **My value** | Enter a number such as `2.5` without a unit. Clear it to restore the original result. |
| **Show** | Hide or show a measure. Keep at least 1 visible. |
| **Move up**, **Move down** | Change the order. |

A value you enter stays **Unverified**. Clear the value to see that measure's chart again. When the result is **No eligible records**, you cannot enter a number.

**A hidden measure stays in the downloaded file.** Share a copy only with people who may see all its data.

## Update the dashboard

The file shows fixed results. When you have new totals, give the assistant the saved copy if you may share it.

> Update my dashboard for the new period. Keep my display settings and relevant notes. Remove my manual values for the old period.

Ask the assistant to add or remove a measure. To change a rule, ask for a [guided review](BEGINNERS-GUIDE.md#start-the-guided-review).
