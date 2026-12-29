# Help and troubleshooting

[Web KPI System](../README.md) · [All guides](README.md) · [Install](INSTALL.md) · [First review](BEGINNERS-GUIDE.md)

**What are you trying to do?**

| I want to… | Start here |
| --- | --- |
| Get the skill working | [Check the installation](INSTALL.md#test-the-installation) |
| Try a dashboard first | [Open a fictional store](BEGINNERS-GUIDE.md#try-the-sample) |
| Choose several numbers at once | [Compare the starter sets](BEGINNERS-GUIDE.md#choose-a-set) |
| Pick up where I left off | [Continue a review](#how-can-i-pause-or-check-progress) |
| Change what I see | [Add a number](#how-do-i-add-a-number) · [Restore a chart](#why-is-my-chart-missing) |
| Review an app change | [Check a new page](#what-if-we-added-a-page) · [Check future changes](#can-i-turn-page-checks-on-or-off) |
| Keep my changes | [Save the right file](#which-file-should-i-keep) · [Find a missing edit](#why-did-my-dashboard-edits-disappear) |
| Use my records | [Build a live dashboard with AI](LIVE-DASHBOARD.md) · [Check a missing result](#why-is-one-number-missing) |
| Understand a difference | [Compare two totals](#why-do-the-website-and-app-show-different-totals) |

## What should I measure first?

Start with a question, such as **“How many orders do I need to ship tomorrow?”**

The assistant might suggest counting paid orders with items left to ship. If you’re unsure, say **“I don’t know.”** The assistant can suggest how to check.

## What if I only have notes?

Describe your notes. Keep customer details private.

For example, your notes might show 10 visits. To count returning customers, you need a way to tell which visits belong to the same person.

## How can I pause or check progress?

| Say this | What happens |
| --- | --- |
| **Where are we?** | See progress and the next step. |
| **Pause here**, **stop** or **quit** | Save your choices, known gaps and next task privately. If the assistant cannot save, keep the summary. |
| **Continue where I left off.** | Pick up at the next open question. |

**Choose · 60% reviewed (6 of 10)** means 4 suggestions still need review. Asking for an explanation leaves the percentage unchanged.

A question you set aside counts as reviewed. Even at 100%, you can say **“Show me what I saved for later.”** [See a progress example](BEGINNERS-GUIDE.md#stop-and-resume)

<a id="my-saved-instructions-use-the-earlier-phase-numbers"></a>

## Can I continue an older review?

Point to your private review folder or share the saved summary. The assistant checks what changed and keeps choices that still apply.

If there’s no earlier record of your app’s pages, the assistant can check what you have now. Tell it which changes you know about. Keep the new review for next time.

<a id="where-are-my-phase-1-findings"></a>

## Where are my findings?

Look in your private review folder or chat. The summary explains the results. After you [choose a set](BEGINNERS-GUIDE.md#choose-a-set) or review numbers individually, your tracking list shows how to check each number and what you still need to decide.

Ask **“How did you check that?”** for details. Ask for a PDF if you want a separate report.

## Can I use a document I already have?

Yes. Show the assistant a report you can share. It can suggest which numbers and layout to reuse.

The assistant checks how the report counts each number. Your dashboard needs a connection to the records to stay up to date.

## Why is one number missing?

**Unknown** means the assistant could not confirm a result. **Late data** means the expected update is missing. You can still use the other checked numbers.

On a connected dashboard, select **Refresh**. If the number is still missing, open **Details** on its card. Tell the assistant which number and date to check.

Keep private records and access codes out of chat.

## When does my app change?

Choosing a number leaves your app unchanged. The assistant needs permission to change your app, give someone access or connect your records. You approve publication separately.

## Can I make a dashboard before anyone uses my app?

Yes. Ask **“Make a private dashboard from my list. Show Unknown for missing numbers.”** The guide explains which records you’ll need.

To try the controls, open a [dashboard with fictional data](CHART-EXAMPLES.md).

## How do I add a number?

In your sample, open the page you want. Select **Add KPI**. Choose a suggestion or select **Create a KPI**.

Select **Save a copy** before closing the sample. The assistant checks any new counting rule with you before it becomes part of the live dashboard. [See how to change the layout](DASHBOARD.md#make-the-sample-yours).

## What if we added a page?

Tell the assistant **“Update my dashboard. We added a Returns page.”**

Open the page you want in the updated sample. Select **Add KPI**. Under **New suggestions**, select **Add** to place a widget on that page. [Try the store example](MAINTENANCE.md#try-a-suggestion).

If the app lost a page or a report changed, the assistant flags numbers that need a check. You decide whether to remove a card.

## Can I turn page checks on or off?

Say **“Check for new KPIs whenever we change a page.”** Your assistant saves this choice with your private review when it can. It checks changes during work with Web KPI System. It does not watch the project between sessions.

To stop, say **“Stop checking my page changes.”** If you also approved a reminder in the project instructions, ask to remove it. [How continual monitoring works](MAINTENANCE.md#check-every-page-change)

## Why are there no new suggestions?

A new page may use a number you already track. The assistant also leaves out ideas you skipped or saved for later and numbers you may not see.

Open the latest copy. Ask **“What did you find on the new page?”** You can also ask to see saved ideas.

**Refresh** gets current totals on a connected dashboard. To look for new numbers, ask the assistant to [review changes to the app](MAINTENANCE.md).

## Where did a card go?

Open the page where you last saw it. Clear **Only show numbers to check** if that box is checked.

- If the card is hidden, select **Edit dashboard**, check the box beside the number and select **Apply changes**.
- If the card is on another page, select **Add KPI** on the page you want and choose **Move here**.
- If you used **Remove from page**, select **Add KPI** and add the number again.

On a live dashboard, ask the assistant to check the page and your access. A number may be visible only to a different team.

## What if I don’t know where the numbers come from?

In **Set up live data**, select **I’m not sure** for the source. If you don’t know where the dashboard should run, select **Help me decide**. You can save a draft with those questions open.

Tell the assistant **“I usually check this number on the Orders page.”** It can look for the records in the part of the project you let it read. You can [ask AI to plan a live dashboard](LIVE-DASHBOARD.md) or keep using the sample.

## Which file should I keep?

| Button | What you get |
| --- | --- |
| **Save a copy** | `KPI-dashboard.html` contains the editable dashboard, including hidden numbers, suggestions and notes. |
| **Save setup plan** | `KPI-setup.json` contains your page names, labels, layout and connection choices. It leaves out totals, notes and passwords. |

Keep both files private. Tell the assistant where you saved the plan. Share the dashboard only if you may share everything it contains. Saving either file leaves your app unchanged.

## Why does my setup show progress before the dashboard connects?

**100% reviewed** on the setup form means you reached the end of its four questions. You can still have **0 live connections verified**.

The assistant checks each result against a separate record or report after a refresh. Ask **“Which number can we check first?”** to begin. [How the checks work](IMPLEMENTATION.md#what-the-assistant-does)

## Can I check a number without signing in?

Yes, if you have a report, screenshot or code you can share. **Unverified** means the assistant couldn’t check the result.

> Check my sales report only. Tell me what you can confirm. Leave the store closed.

If you need to sign in, use your usual secure sign-in page. Keep passwords, tokens and verification codes out of chat.

If you’re already signed in, the assistant can check only what your account can see. A test that skips sign-in cannot confirm that sign-in works.

## Why does the report show Unknown instead of 0?

**0** means there were none. **Unknown** means the records can’t tell us how many.

| What the records show | Photo coverage |
| --- | --- |
| 8 items. None has a saved photo. | 0 of 8 items (0%) |
| No items to check. | No percentage to calculate. |
| 8 items. The photo records are missing. | Unknown |

If a panel still shows **Loading**, bring it into view. Read the result after loading finishes.

## Why do the website and app show different totals?

The reports might count different things. For example, someone can press **Save** twice and create 1 record.

1. Check that both reports use the same account, user role, dates, time zone and filters.
2. Compare the update times and app versions.
3. Ask the assistant to count both ways using the same records.

Keep both counting rules until you know why the results differ. See the [repair shop example](EXAMPLE.md).

## Why did I receive a plan without a connected dashboard?

A plan lists your choices. To connect each number, the assistant needs the right records and your permission.

Ask **“What do you need from me next?”** The assistant helps you check each result. [Follow the setup steps](DASHBOARD.md)

## Does Traced mean my dashboard reads live data?

No. **Traced** means the assistant found the records and how to count them. A live dashboard must also load and refresh the numbers.

Check the date. Compare the result with your records.

If the source is **Partial** or **Unknown**, look for the next check in your private guide. [See the inventory example](../examples/inventory-guide.md)

## Do I need a website for a private copy?

No. Open `KPI-dashboard.html` in your browser. A saved copy won’t update automatically. Ask for a new copy using the latest approved totals. The [studio example](STUDIO.md) uses daily summaries. The [Cedar Classes example](CEDAR.md) reads the weekly records each time you open the page.

## Why did my dashboard edits disappear?

**Apply changes** updates only the open page. Save a copy before you close or reload it.

1. Select **Save a copy**.
2. Open the newest `KPI-dashboard.html` in Downloads.
3. Check your changes.
4. If the copy is correct, select **I checked my copy** in the original window.

If the download fails, leave the original window open. Select **Save a copy** again.

## How do I undo a change?

If you’re still editing, select **Cancel**. If you already applied your changes, select **Undo last edit** to reverse the most recent set. Earlier edits stay in place.

Once you select **I checked my copy**, the undo history clears. To recover an older version, open the earlier file if you kept it.

## Does a number I enter replace the reviewed result?

No. **My value** is your own entry. It stays **Unverified**. Open **Details** to see the original number and how the assistant checked it.

## Why is my chart missing?

Open **Details** to see the periods. A chart needs 2 to 12 comparable periods. The [chart examples](CHART-EXAMPLES.md) show 6 months.

On a live dashboard, you may have access to today’s total only. Ask which earlier periods are available and whether you can see them.

If the file has comparable results, use these steps.

1. In your offline copy, select **Edit dashboard**.
2. Under **Display**, select **Charts** or **Both**.
3. Select **Edit** beside the number.
4. Clear **My value** if you entered a number.
5. Under **Chart**, select **Bars** or **Line**.
6. Select **Apply changes**.

Open **Details** to see the original values. A gap in a chart means the value is unavailable. See [how to compare periods](DASHBOARD.md#compare-periods-with-a-chart).

## Can I hide a KPI to keep it private?

No. Your download includes hidden numbers, suggestions and other pages. Share it only with people allowed to see everything in the file.

## Can I exclude public searches?

Yes. Say **“Use only my local files. Do not search the web.”**

With permission, the assistant can look up a term using general search words. It lists the sources. Your records still determine the count.

## Can I start with the user experience and leave the report for later?

Yes. Ask **“How long do customers wait for search results? Save the report for later.”**

The assistant checks when customers can use the results or see that nothing matched. A page can keep loading after the server replies.

You can choose a set or review one suggestion at a time. The assistant waits for your decision. Use the summary and tracking list now and ask for a PDF later if you need one.

## Why does the report say “STE conformance unverified”?

This message concerns the wording of the report. The assistant couldn’t complete every check for ASD-STE100 Simplified Technical English (STE). For example, it might lack the required dictionary.

Your review note lists the remaining language checks. See the results for each number separately. [Read the language guide](../skills/web-kpi-system/references/language.md).

## How do I report a problem safely?

Keep project reports and screenshots private. Use fictional records to show the problem.

1. Name the assistant, skill version, and review mode.
2. Give the shortest prompt that reproduces the problem.
3. Show the expected result and the actual result.
4. Remove credentials, private links, and personal data.
5. Send the example to the project maintainer through an approved channel.

For a security issue, use the [private reporting instructions](../SECURITY.md).

[Back to help](#help-and-troubleshooting) · [Dashboard guide](DASHBOARD.md) · [All guides](README.md)
