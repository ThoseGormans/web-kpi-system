# Make your dashboard and connect your numbers

[Web KPI System](../README.md) · [All guides](README.md) · [Choose what to track](BEGINNERS-GUIDE.md) · [Examples](EXAMPLES.md)

**Try the sample first.** You can change the layout without touching your business records. Keep your sample offline or [ask AI to help you build a live dashboard](LIVE-DASHBOARD.md).

The [reviews and search demo](EXAMPLES.md#try-reviews-and-search) has its own controls. Select **3D** to change the look of the charts. Select **Use my own numbers** for help planning a connection. The setup form below belongs to the standard dashboard.

## Make the sample yours

Open the sample the assistant gave you. Each widget is a card that shows a number you can track, called a key performance indicator (KPI). You can also [try a fictional example](#try-the-example).

In [the store sample](EXAMPLES.md#try-the-store), select **Add KPI**. Under **Other numbers**, select **Add** beside **Unpaid checkouts**. Open **Details** to compare **60 unpaid checkouts** in June with **30** in May.

![The store offers two new suggestions from its Returns page in Add KPI.](assets/kpi-picker.png)

| I want to… | What to select |
| --- | --- |
| Group numbers by topic | **Add page**. Give it a name such as **Shipping**. |
| Rename, move or remove a page | Open that page. Select **Page options**. |
| Try a number from a new app page | Open the dashboard page you want. Select **Add KPI**. Under **New suggestions**, select **Add** beside the number. |
| Add my own idea | Select **Add KPI** and then **Create a KPI**. |
| Move a card or make it wider | Select **Edit dashboard**. Select **Edit** beside the number. Change **Page** or **Width**. Select **Apply changes**. |
| Put a number back on the list | Edit the card. Check **Remove from page**. Select **Apply changes**. Find it again under **Add KPI**. |
| Keep this version | Select **Save a copy**. Open the new file to check it. |

The sample works offline. Adding a number lets you try it. Before connecting a new number, the assistant checks with you how to count it.

If you have a report you like, show the assistant a copy you may share.

> Use my weekly sales report as a guide. Show paid orders first.

## Set up your dashboard

**This step is optional.** Say **“Help me build a live dashboard using my current setup.”** The assistant checks your existing app and saved choices. It asks for one missing choice at a time. To make a plan yourself, select **Set up live data**.

1. **Where will you open it?** Start with your existing app if it has a private page.
2. **Who can see it?** Choose yourself or the people who need these numbers.
3. **When should it update?** Choose when you open it or once a day.
4. **Where do the numbers come from?** Use the same source for numbers that come from the same records. Change the source for any exceptions.

For example, your dashboard could run on Vercel. Paid orders could come from Azure and failed checkouts from your app’s logs. You can also use Google Cloud, a report or an existing service.

![The private plan lists Vercel, updates when opened, three KPIs from Azure and one from activity logs. All four connections still need checking.](assets/connection-plan.png)

**100% reviewed** means you’ve seen all four questions. You can still have choices open. In this example, **0 of 4 live connections verified** means all four connections still need a check.

Unsure which option to choose? Tell the assistant **“I check sales on the Orders page.”** The assistant can look for the source in your project.

Select **Review plan**, then **Save setup plan**. Keep `KPI-setup.json` private. Copy the suggested request under **Build a live dashboard with AI** into chat and tell the assistant where you saved the file.

> Use my setup plan. Show me what you need to connect the first number.

Your sample stays offline. Your plan tells the assistant how you want the live dashboard to work. Keep your dashboard copy for any new numbers you want to discuss.

The assistant explains what needs to change. You approve access and app changes before the assistant connects your records.

Use your usual sign-in screen. Keep passwords, access codes and customer details out of the dashboard, plan and chat.

## Check the connection

1. Open your dashboard with an account that may see the results.
2. Select a complete day, such as yesterday.
3. Compare a total with the original records for the same store and day.
4. Check the last update time after a refresh.
5. Tell the assistant if you find a difference.

The assistant checks every chosen measure, including what happens when an update fails. It reports which results match and what’s still missing.

> **Put it to work · Check dashboard connections · 50% verified (1 of 2)**
>
> Paid orders match for June 30. The shipping report is unavailable. Orders awaiting shipment remain **Unknown**.

If access is missing, the assistant tells you the next step. It can continue with other sources. A saved plan or an offline file cannot confirm a connection.

See [how the assistant checks the numbers](IMPLEMENTATION.md). Publishing your dashboard needs separate permission.

## Read a result

Read the number and its **Next step**. Select **Details** to see how the assistant counted it and what records it checked.

Open **Reference details** if you need the exact rule number, version or approval status.

If a connected number is missing or late, select **Refresh**. If it is still missing, open **Details** to check the source.

If only some numbers need attention, select **Only show numbers to check**. Clear the box to see the whole page again.

The filter changes what you see. A saved copy still contains hidden numbers and suggestions.

## Keep a private copy

Ask **Make an editable copy for my computer**. Open `KPI-dashboard.html` in a browser. Your private guide, `IMPLEMENTATION.md`, explains the checks.

The copy works offline and shows fixed results. Editing it leaves your app unchanged.

## Try the example

If you have `KPI-dashboard.html`, double-click it. To try the fictional repair dashboard, use these steps.

1. On the [repository page](https://github.com/ThoseGormans/web-kpi-system), select **Code → Download ZIP**.
2. Extract the ZIP file.
3. Open **skills → web-kpi-system → assets**.
4. Double-click **dashboard.html**.

If you see code, use **Open with** to select your browser.

[Preview the fictional dashboard](dashboard-preview.png)

**Alder Repairs received 2 new requests on May 4.** Use those 2 requests to plan staffing.

Here’s why the numbers differ in this fictional example. All times use Coordinated Universal Time (UTC).

| Measure | Result | What it tells you |
| --- | ---: | --- |
| New requests | 2 | Both requests appear on the repair list. |
| Website report | 6 | People pressed Send 5 times. The report counted 1 press twice. |
| Missing request | 1 | Someone pressed Send, but 1 task still had no saved request at 00:10 on May 5. |

**Draft** means you still need to decide how to count these numbers.

| Label | Meaning |
| --- | --- |
| **Checked** | The number matches the records. |
| **Numbers differ** | The records disagree or count different things. |
| **Needs a check** | The assistant could not confirm the number. |
| **Suggested rule** | You still need to decide how to count this number. |

## Compare periods with a chart

Use 2 to 12 comparable periods in date order. Keep the same rule, unit, and filters for all periods.

> Use bars to show monthly orders. Leave a gap for each missing month.

Select a chart to see all periods and exact values in **Details**. **Latest** shows the check for the last period. The chart leaves a gap when a value is missing.

Each chart's scale includes 0. Check the scale before comparing it with another chart. [Store and service examples](CHART-EXAMPLES.md)

## Edit and save a copy

1. In your offline copy, select **Edit dashboard**.
2. Select **Edit** beside the number you want to change.
3. Select **Apply changes** to preview all your edits.
4. Select **Save a copy** before you close the page.
5. Open the downloaded file to see your edits.
6. If the copy is correct, select **I checked my copy** in the original window.

To hide a number, clear the box beside it. Check the box to show it again. Keep at least 1 number visible.

**Cancel** discards changes you haven’t applied. Before you save, **Undo last edit** reverses only the last set of changes you applied.

If your browser asks to replace a file, choose a new name to keep both copies.

| Control | What it does |
| --- | --- |
| **Dashboard title**, **Display label**, **Note** | Change the title, rename a measure, or add a reminder. |
| **Layout** | Arrange measures as **Cards** or **Rows**. |
| **Display** | Choose **Numbers** for values, **Charts** for trends, or **Both**. |
| **Chart** | Choose **Bars**, **Line**, or **None**. Exact values stay in **Details**. |
| **My value** | Enter a number such as `2.5` without a unit. Clear it to restore the original result. |
| **Page** | Choose the page for this card. |
| **Width** | In the **Cards** layout, choose **Wide** to fill a row. Choose **Standard** to share a row. |
| **Move up**, **Move down** | Change the order. |

A value you enter stays **Unverified**. Use **Details** to compare it with the original. Clear your entry to restore the usual next step and any chart. When the result is **No eligible records**, you cannot enter a number.

**A hidden measure stays in the downloaded file.** Share a copy only with people who may see all its data.

## Update the dashboard

For a single app change, say **“Update my dashboard.”** To repeat the check as you develop pages, [turn on continual KPI monitoring](MAINTENANCE.md#check-every-page-change).

The assistant adds new suggestions to the updated sample. Go to the page where you want a widget. Select **Add KPI → New suggestions**, then **Add** beside the number you want. [Try it with Returns](MAINTENANCE.md#try-a-suggestion).

**Want to check a total?** Say **“Check my dashboard”** and name the result you want to compare with your records.

### Get fresh totals

For a connected dashboard, check the last update time. If an update is late, ask which source needs attention.

For a new offline copy, give the assistant the saved file only if you may share it.

> Update my dashboard for the new period. Keep my display settings and relevant notes. Remove my manual values for the old period.

To change what a live number counts, ask for a [guided review](BEGINNERS-GUIDE.md#start-the-guided-review).
