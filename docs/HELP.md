# Help and troubleshooting

[Web KPI System](../README.md) · [Installation](INSTALL.md) · [Owner’s guide](BEGINNERS-GUIDE.md) · [Dashboard guide](DASHBOARD.md)

## I built my app alone. What should I measure first?

Describe the type of app and what people use it to do. If you already supplied that information, the assistant starts with your description. It suggests high-level measures and checks what the app already records.

> Use $web-kpi-system for Phase 1. I have no dashboard. Use only this project’s local code.
>
> Suggest 1 result worth tracking. Show its definition, source, page, and implementation plan. Explain what I could do if it changes.

For example, if you run a store, you might track **Paid orders awaiting shipment**. That count helps you plan what to pack today. See [how to choose the counting rule](BEGINNERS-GUIDE.md#from-a-feature-to-your-first-kpi).

## Do I need to add analytics first?

No. A saved order, payment, or appointment may already contain what you need. The assistant checks what the project records and whether anyone already uses it in a report.

If a field is missing, the assistant explains what it would help you measure. You decide whether to collect it. A review does not add tracking or change your code.

## Where are my phase 1 findings?

Check your private review folder for `KPI-FINDINGS.pdf` and the current `KPI-REGISTER.md`. The illustrated report in Portable Document Format (PDF) shows what the assistant found, even if you have no measures yet.

**Phase 1 only**, **full review**, and **guided review** include both files, even for a draft. The findings include recommended measures, definitions, page locations, and implementation instructions. Each new rule starts as **Pending**.

An audit, verification, proposal, or dashboard from a known list does not require the PDF. To request the findings separately, say **Run phase 1 only**.

If export is restricted, the assistant must explain the limit and keep restricted details out of files and chat. If it cannot create or inspect every page, the PDF is **not ready**. Ask which check or [local tool](INSTALL.md#what-the-assistant-needs) is missing.

## Can I ask for more detail on one page?

Name the page and the KPI. For example, ask **Expand idle carts on the owner’s Carts page. Show time bands, item counts, and checkout state.**

The assistant checks which fields exist. It links the detailed rules to the main KPI and names the required app changes. You can review these choices in phase 2.

## When does my application change?

In phase 3, the assistant implements the changes you approved and authorized for the named pages. It uses the implementation prompts from phase 1. Phase 4 tests the changed behavior and records defects and retests.

In phase 5, you choose the environment for user testing and authorize the release. You receive the deployed version, the page to open, expected results, and the rollback steps. You record the outcome after you test the app.

## Can I make a dashboard before anyone uses my app?

Yes. Ask for a private phase 6 draft with **Unknown** for missing results. Its guide explains which records to check when they become available.

> Use suggested settings. Leave all new rules pending. Show Unknown where I have no data.

To try the controls with fictional results, open a [sample dashboard](CHART-EXAMPLES.md). Keep fictional totals separate from your own results.

## Can I check a key performance indicator (KPI) without signing in?

Yes. Use the code, reports, or screen images you have permission to share. The assistant marks unseen screens and results as **Unverified**.

> Audit the checkout code only. Tell me which results need a screen check. Do not open the store.

If you need to sign in, use the project’s secure browser procedure. Never paste a password, session token, or verification code into the conversation.

An existing session shows what the current user can see. A simulated sign-in cannot verify the real sign-in provider.

## Why does the report show Unknown instead of 0?

A count of **0** means the records confirm that nothing met the counting rule. **Unknown** means the evidence does not establish the answer.

| What the records show | Photo coverage |
| --- | --- |
| 8 eligible items. None has a saved photo. | 0 of 8 items (0%) |
| No eligible items. | No eligible items. The percentage is undefined. |
| 8 eligible items. The photo records are unavailable. | Data unavailable. The percentage is unknown. |

If a panel still shows **Loading**, bring it into view. Check it again after loading finishes.

## Why do the website and app show different totals?

The reports can use the same label for different rules. For example, 2 presses of **Save** can produce 1 saved record.

1. Check the selected account, role, filters, time zone, and reporting period.
2. Compare the update times and application versions.
3. Ask the assistant to calculate each result from the same source data.

Keep both definitions visible until you know why the results differ. See the [worked example](EXAMPLE.md).

## What if my app supports several tasks?

The assistant compares the tasks with [starting lists](../skills/web-kpi-system/references/selection.md) for different types of apps. A parts store can track paid orders and completed repair visits separately. Payment alone cannot confirm a completed repair.

If no list fits, describe what a user should be able to finish. Ask the assistant to suggest a measure and find a record that confirms success.

## Why did I receive a plan without a dashboard file?

The six-phase workflow ends with a choice about a sample dashboard. A plan-only request stops with the plan. To build a local sample now, use the [dashboard request](BEGINNERS-GUIDE.md#create-an-editable-dashboard).

> Create an editable dashboard from my KPIs. Use suggested settings.

The assistant can build a local copy from your plan or KPI list. You receive `KPI-dashboard.html` and `IMPLEMENTATION.md`. Keep both files private.

If the assistant cannot create the file, it must say so. Ask for the KPI list in the conversation. If permitted, give the list to an assistant that can create files.

## My saved instructions use the earlier phase numbers

Describe the work you want to resume. The dashboard called **phase 5** in the earlier five-phase process is now **phase 6**. The current phase 5 releases app changes to a named environment for user testing.

> Resume my earlier dashboard draft. Use the saved rules and display choices. Build the private sample only.

For a saved review, provide its version, decisions, and completed work. The assistant can use those records to find the matching phase. Permission for an earlier dashboard draft covers that draft only.

## Does Traced mean my dashboard reads live data?

No. **Traced** describes the evidence for a KPI's source. Rule approval, the check of the number, and the live connection each have a separate status.

If the source is **Partial** or **Unknown**, open your private `IMPLEMENTATION.md`. Find the KPI's next check. See the [inventory example](../examples/inventory-guide.md) for a missing export result.

## Can I see the dashboard questions before I build?

Yes. Ask for the [phase 6 questions](../skills/web-kpi-system/references/phase-6.md#ask-1-question-at-a-time) only.

> Show me the dashboard questions for my plan. Skip the choices I already made. Do not create files.

## Do I need the ZIP file or a website to use my dashboard?

No. Open `KPI-dashboard.html` directly in your browser. Use the repository ZIP only if you want the complete skill and the examples.

To prepare for another environment, give the assistant its name. The [implementation guide](IMPLEMENTATION.md) explains what to check. Publication or deployment requires separate authorization.

You can open `IMPLEMENTATION.md` in a text editor. You can also ask the assistant to explain the guide in your private conversation.

## Why did my dashboard edits disappear?

**Apply changes** updates only the open page. If you close or reload the page before you save a copy, you lose your changes.

**Save a copy** downloads `KPI-dashboard.html`. Open the most recent download to see your saved changes.

If the download fails, leave the original window open. Select **Save a copy** again. Select **I checked my copy** only after you verify the download.

## Does a number I enter replace the reviewed result?

No. A number you enter in **My value** remains unverified. **Details** keeps the original source, counting rule, check result, and approval status.

## Why is my chart missing?

Open **Details** to check the periods. A chart needs 2 to 12 comparable periods. The [chart examples](CHART-EXAMPLES.md) show 6 months.

If the file has comparable results, check these settings.

1. Select **Edit dashboard**.
2. Under **Display**, select **Charts** or **Both**.
3. Clear **My value** for this measure.
4. Under **Chart**, select **Bars** or **Line**.
5. Select **Apply changes**.

**Numbers** hides all charts. **None** hides 1 chart. Both settings keep the history.

**Charts** shows the graph first. If a measure has no chart, you see its value or data status. Open **Details** to see every original value.

**My value** hides the chart until you clear the field. A gap in the chart means the value is unavailable.

## Can I hide a KPI to keep it private?

No. Your download includes hidden measures and values for every period. Share it only with people who have permission to see all the data in the file.

## Can I exclude public searches?

Yes. Say **Use local evidence only**.

When you permit public research, the assistant uses generic search terms. It records the source and date. An external example cannot establish what your project tracks or set an approved target.

## Why does the report say “STE conformance unverified”?

The [language guide](../skills/web-kpi-system/references/language.md) uses ASD-STE100 Simplified Technical English (STE), Issue 9. The message means that some language checks remain incomplete. It does not change the KPI verification result.

Ask which checks remain open. Sentence length alone cannot confirm that the words have approved meanings.

## How do I report a problem safely?

Keep project reports and screenshots private. Use fictional records to show the problem.

1. Name the assistant, skill version, and review mode.
2. Give the shortest prompt that reproduces the problem.
3. Show the expected result and the actual result.
4. Remove credentials, private links, and personal data.
5. Send the example to the project maintainer through an approved channel.

If you suspect a security issue, contact the maintainer privately. Do not post sensitive details in a public issue.
