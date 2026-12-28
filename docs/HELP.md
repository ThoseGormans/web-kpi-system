# Help and troubleshooting

[Web KPI System](../README.md) · [Installation](INSTALL.md) · [Owner’s guide](BEGINNERS-GUIDE.md) · [Dashboard guide](DASHBOARD.md)

## I built my app alone. What should I measure first?

**What do people use your app to do?** For example, customers can order books for collection.

The assistant uses your description to suggest key performance indicators (KPIs). If the app type is unclear, it asks what type it is. It identifies the records your app already saves.

> Use $web-kpi-system for Phase 1. I have no dashboard. Use only this project’s local code.
>
> Show me one decision card. Explain what I could track, why it matters, and what my records can prove.

For example, if you run a store, you might track **Paid orders awaiting shipment**. That count helps you plan what to pack today. See [how to choose the counting rule](BEGINNERS-GUIDE.md#from-a-feature-to-your-first-kpi).

## Do I need to add analytics first?

No. A saved order, payment, or appointment may already contain what you need. The assistant looks for these records and reports that use them.

If a field is missing, the assistant explains what it would help you measure. You decide whether to collect it when you review the findings in phase 2.

## Where are my phase 1 findings?

Open `KPI-FINDINGS.pdf` in your private review folder. This report shows what your app tracks, which KPIs to add, and where to show them. Use the matching `KPI-REGISTER.md` for each rule, change, and test.

You can review the files after you choose a set or review individual recommendations and finish the definitions you chose. After checking the files, the assistant summarizes your choices, the main findings, and any important gaps in chat.

Both files use the same report version. A card number such as **dc01** identifies the same choice in both.

If you decline every recommendation, both files show those exclusions. They also list the existing application dashboards and alerts found during the review. You can still approve the report.

Phase 1 stays open until you approve the exact version the assistant presents. To change a definition, tell the assistant what to correct. You receive a revised PDF and register to review.

If you requested only an audit, check, plan, or dashboard, ask **Run phase 1 only** to get the report.

If export is restricted, the assistant explains which details it can share. If it cannot create and inspect every page, it marks the PDF **not ready**. Ask which check or [local tool](INSTALL.md#what-the-assistant-needs) is missing.

## Can I ask for more detail on one page?

Name the page and the KPI. For example, ask **Expand idle carts on the owner’s Carts page. Show time bands, item counts, and checkout state.**

The assistant identifies the fields your app already has and links each detailed rule to the main KPI. It names the app changes you would need.

Changing an approved definition requires a revised report. Phase 2 uses the approved version.

## When does my application change?

In phase 3, the assistant uses the approved prompts to change the pages you named. In phase 4, it tests the results, fixes errors, and tests again.

In phase 5, you choose the environment for user testing and authorize the release. You receive the version, page, expected result, and steps to restore the previous version. Record your result after you test the app.

## Can I make a dashboard before anyone uses my app?

Yes. Ask for a private phase 6 draft with **Unknown** for missing results. Its guide explains which records to read when they become available.

> Use suggested settings. Leave all new rules pending. Show Unknown where I have no data.

To try the controls, open a [dashboard with fictional data](CHART-EXAMPLES.md).

## Can I review a KPI without signing in?

Yes. Use the code, reports, or screen images you have permission to share. The assistant marks unseen screens and results as **Unverified**.

> Audit the checkout code only. Tell me which results need a screen check. Do not open the store.

If you need to sign in, use the project’s secure browser procedure. Never paste a password, session token, or verification code into the conversation.

An existing session shows what the current user can see. A simulated sign-in cannot verify the real sign-in provider.

## Why does the report show Unknown instead of 0?

A count of **0** means the records confirm that nothing met the counting rule. **Unknown** means the records cannot tell you how many.

| What the records show | Photo coverage |
| --- | --- |
| 8 eligible items. None has a saved photo. | 0 of 8 items (0%) |
| No eligible items. | No eligible items. There is no percentage to calculate. |
| 8 eligible items. The photo records are unavailable. | Data unavailable. The percentage is unknown. |

If a panel still shows **Loading**, bring it into view. Read the result after loading finishes.

## Why do the website and app show different totals?

The reports can use the same label for different rules. For example, 2 presses of **Save** can produce 1 saved record.

1. Compare the selected account, role, filters, time zone, and period on both reports.
2. Compare the update times and application versions.
3. Ask the assistant to calculate each result from the same source data.

Keep both definitions visible until you know why the results differ. See the [worked example](EXAMPLE.md).

## What if my app supports several tasks?

The assistant compares the tasks with [starting lists](../skills/web-kpi-system/references/selection.md) for different types of apps. A parts store can track paid orders and completed repair visits separately. Payment alone cannot confirm a completed repair.

If no list fits, describe what a user should be able to finish. Ask the assistant to suggest a measure and find a record that confirms success.

## Why did I receive a plan without a dashboard file?

A request for a plan ends before the assistant builds the file. To build a [local dashboard](BEGINNERS-GUIDE.md#create-an-editable-dashboard), send this request.

> Create an editable dashboard from my KPIs. Use suggested settings.

Keep the dashboard and its guide private.

If the assistant cannot create files, ask for the KPI list. If you may share it, use it with an assistant that can create files.

## My saved instructions use the earlier phase numbers

Describe the work you want to resume. The dashboard called **phase 5** in the earlier five-phase process is now **phase 6**. The current phase 5 releases app changes to a named environment for user testing.

> Resume my earlier dashboard draft. Use the saved rules and display choices. Build the private sample only.

For a saved review, provide its version, decisions, and completed work. The assistant can use those records to find the matching phase. Permission for an earlier dashboard draft covers that draft only.

## Does Traced mean my dashboard reads live data?

No. **Traced** means the assistant found the records and how the KPI uses them. Read the guide to see whether a live connection exists.

If the source is **Partial** or **Unknown**, open your private `IMPLEMENTATION.md`. Find the KPI's next check. See the [inventory example](../examples/inventory-guide.md) for a missing export result.

## Can I see the dashboard questions before I build?

Yes. Ask for the [phase 6 questions](../skills/web-kpi-system/references/phase-6.md#ask-1-question-at-a-time) only.

> Show me the dashboard questions for my plan. Skip the choices I already made. Do not create files.

## Do I need the ZIP file or a website to use my dashboard?

No. Open `KPI-dashboard.html` directly in your browser. Use the repository ZIP only if you want the complete skill and the examples.

Read `IMPLEMENTATION.md` in a text editor or ask the assistant to explain it. To put the dashboard online, follow the [implementation guide](IMPLEMENTATION.md). You authorize that release separately.

## Why did my dashboard edits disappear?

**Apply changes** updates only the open page. If you close or reload the page before you save a copy, you lose your changes.

**Save a copy** downloads `KPI-dashboard.html`. Open the most recent download to see your saved changes.

If the download fails, leave the original window open. Select **Save a copy** again. Select **I checked my copy** only after you verify the download.

## Does a number I enter replace the reviewed result?

No. A number you enter in **My value** remains unverified. **Details** keeps the original source, counting rule, check result, and approval status.

## Why is my chart missing?

Open **Details** to see the periods. A chart needs 2 to 12 comparable periods. The [chart examples](CHART-EXAMPLES.md) show 6 months.

If the file has comparable results, use these steps.

1. Select **Edit dashboard**.
2. Under **Display**, select **Charts** or **Both**.
3. Clear **My value** for this measure.
4. Under **Chart**, select **Bars** or **Line**.
5. Select **Apply changes**.

Open **Details** to see the original values. A gap in a chart means the value is unavailable. See [how to compare periods](DASHBOARD.md#compare-periods-with-a-chart).

## Can I hide a KPI to keep it private?

No. Your download includes hidden measures and values for every period. Share it only with people who have permission to see all the data in the file.

## Can I exclude public searches?

Yes. Say **Use local evidence only**.

Phase 1 normally checks official guidance for app health and the tasks your app supports. The assistant searches with generic terms and records each source link, date, definition, and reason it fits.

Your project records establish what the app tracks. If you request a local-only review, the report says which public research it could not check.

## Can I start with the user experience and leave the report for later?

Yes. For example, ask **Help me decide whether search needs work. Check the journey first. Leave the PDF for later.**

The assistant checks when the results for the current search become usable. An empty result can count if the app confirms it. A successful server response alone cannot show what the user saw.

You can choose a set or review one recommendation at a time. The assistant explains it and waits for your choice. Phase 1 stays open if you defer the report.

## Why does the report say “STE conformance unverified”?

The message means the assistant could not finish all the checks for ASD-STE100 Simplified Technical English (STE). For example, it may lack the dictionary needed to confirm the correct meaning of a word.

The review note lists the remaining language checks. Look up the KPI test result separately. See the [language guide](../skills/web-kpi-system/references/language.md).

## How do I report a problem safely?

Keep project reports and screenshots private. Use fictional records to show the problem.

1. Name the assistant, skill version, and review mode.
2. Give the shortest prompt that reproduces the problem.
3. Show the expected result and the actual result.
4. Remove credentials, private links, and personal data.
5. Send the example to the project maintainer through an approved channel.

For a security issue, use the [private reporting instructions](../SECURITY.md).
