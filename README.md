# Web KPI System

| 📖 New to Web KPI System? | ☕ Buy me a coffee |
| :--- | :--- |
| Try a review with fictional records. You can follow the example without opening an app or connecting to your data. | If this skill helped you find a counting error, you can support my work on Venmo. |
| **[Try the store and service dashboards](docs/CHART-EXAMPLES.md)** | **[Open Venmo](https://venmo.com/u/BeastISNT)** |

Web KPI System helps you check what each key performance indicator (KPI) on your website or app measures. It documents existing rules and recommends what to track by category. You can create and edit a dashboard with bar or line charts without writing code.

<p align="center"><img src="docs/assets/hero.svg" alt="The website counts 6 event rows. These rows represent 5 button presses. The app counts 2 saved requests." width="1040"></p>

## Overview

A manager needs to assign staff. The website shows **6 new requests**. The mobile app shows **2**.

Both reports match their queries. Only the app counts the requests that the service saved that day. The [worked example](docs/EXAMPLE.md) shows which records explain the difference.

Use the skill with Codex, Claude Code, or an assistant that can read project files. You choose the task, the evidence, and the rules.

## Try a dashboard with charts

The [illustrated examples](docs/CHART-EXAMPLES.md) use 6 months of fictional data. Download the [ZIP file](https://github.com/ThoseGormans/web-kpi-system/archive/refs/heads/main.zip). Extract it and open the **examples** folder.

| Open this file | Question to investigate |
| --- | --- |
| **store.html** | How did paid orders and net sales rise while the paid checkout rate fell? |
| **service.html** | How did more paying subscriptions offset lower advertising payments? |

Double-click either file to open it in your browser. Select a chart to see the exact amounts for each month.

## Create a dashboard you can keep

Give the assistant a short list of measures or use the results of a review. Ask for the file in plain language.

> Start Phase 5. Build a dashboard from my KPI findings. Ask me 1 question at a time.

The assistant suggests a name, measures, and dates from your review. Choose **Numbers**, **Charts**, or **Both**. It skips questions you already answered.

**You do not need the ZIP to open your dashboard.** The ZIP contains the whole skill, its guides, and the fictional examples. Open `KPI-dashboard.html` directly.

For charts, supply totals for 2 to 12 comparable periods. You can also ask for a specific chart.

> Show subscription fees and advertising payments on separate monthly charts. Use the totals after refunds. Leave a gap for each missing month.

1. Open the file in your browser.
2. Select **Edit dashboard**.
3. Under **Display**, choose **Numbers**, **Charts**, or **Both**.
4. Select **Apply changes**.
5. Select **Save a copy**.
6. Open the download to check your changes.
7. If your edits are correct, select **I checked my copy** in the original window.

You can also change the title, layout, labels, order, notes, and individual chart types. The file works offline.

**Details** shows the original rule, values, and source. A number you enter yourself stays **Unverified** and temporarily hides the chart.

Hidden measures remain in the file. Keep it private. For new totals, [ask the assistant to refresh the dashboard](docs/DASHBOARD.md#update-the-dashboard).

## Put the dashboard online

Phase 5 includes a private `IMPLEMENTATION.md` guide. Choose a private website for fixed totals or a connection inside your app for current totals.

The assistant can use your project's deployment tools after you approve the version and destination. Connections and secret changes need separate permission. **Save a copy** only downloads a file.

See the [service implementation example](docs/IMPLEMENTATION.md) for access checks, server settings, and secret storage.

## Find the help you need

| I want to… | Open this guide |
| --- | --- |
| Install the skill or update an earlier copy | [Installation](docs/INSTALL.md) |
| Create, change, or save a dashboard | [Dashboard guide](docs/DASHBOARD.md) |
| See the questions before I build | [Phase 5 questionnaire](skills/web-kpi-system/references/phase-5.md#ask-1-question-at-a-time) |
| Host a report or connect it to my app | [Implementation guide](docs/IMPLEMENTATION.md) |
| Start a review and answer each question | [Owner’s guide](docs/BEGINNERS-GUIDE.md) |
| Review code or screens with optional sign-in | [Access and inspection](docs/BEGINNERS-GUIDE.md#choose-how-to-inspect-the-application) |
| Choose measures for my type of app | [18 starting rules by category](skills/web-kpi-system/references/selection.md) |
| Understand missing data or different totals | [Help and troubleshooting](docs/HELP.md) |
| Continue an earlier review | [Stop and resume](docs/BEGINNERS-GUIDE.md#stop-and-resume) |
| Test the skill or investigate an error | [Developer checks](#developer-checks) |

## Start a review

1. [Install the skill](docs/INSTALL.md).
2. Open the project you want to review.
3. Tell the assistant which decision you need to make.

In **Codex**, try this request.

> Use $web-kpi-system for a guided review of this local project. I need to decide which orders to ship first. Use local evidence only.
>
> Show what the website and app already measure. Propose a dashboard for the shipping team. Ask me about 1 decision at a time.

In **Claude Code**, start the request with `/web-kpi-system`. For another assistant, give it the [complete skill folder](skills/web-kpi-system/).

## How the skill selects KPIs

The assistant first identifies what people do and which record confirms success. It compares existing KPIs with the starting rules for each task.

| Task | Example categories | Example measures |
| --- | --- | --- |
| Sell products online | Conversion, sales, fulfillment | Paid checkout rate, average order value, late orders |
| Keep a household inventory | Activation, data quality, reliability | First saved item, receipt coverage, export success |
| Provide a service | Workload, responsiveness, resolution | Open work, first response time, resolution time |
| Sell subscriptions or advertising | Collections, subscriptions | Subscription fees collected, ad payments received, paying subscriptions |

A parts store that also books repairs can use 2 lists. Payment confirms a sale. It cannot confirm that someone completed a repair.

For other tasks, the assistant can research public sources with generic search terms. Say **Use local evidence only** to exclude public searches. External suggestions cannot confirm what your app tracks or set an approved target.

## The 5 phases of a guided review

1. **Examine the evidence.** Trace each task through the available screens, code, saved records, and reports.
2. **Define.** Compare existing rules with possible measures by category. Identify missing data.
3. **Decide.** Compare both rules on the same source data. Keep, approve, revise, defer, or reject 1 change at a time.
4. **Verify.** Check the selected rules independently. Review the final plan before you approve its version and scope.
5. **Build the dashboard.** Choose **Build now** or **Finish with the plan**. You can return to Phase 5 later.

For a shorter review, say **audit only**, **propose only**, or **verify**. These modes do not ask for approval. Say **stop** to pause or **resume** to continue.

## What you receive

| Private review file | What it contains |
| --- | --- |
| `KPI-REGISTER.md` | Current and proposed rules by category, source evidence, checks, and gaps |
| `DASHBOARD-PLAN.md` | Labels, charts, actions for each role, rule comparisons, and decision history |
| `STATUS.md` | Review mode, version, open decisions, approved scope, and next task |
| `KPI-dashboard.html` | Optional dashboard that you can edit and save in your browser |
| `IMPLEMENTATION.md` | Your dashboard choices, counting rules, checks, and steps to use the dashboard |

The assistant can also keep the review in the conversation. Keep private reports outside the skill folder and out of Git.

## What the review can confirm

- A screen shows what the selected role can see. Code can show how a report calculates a value.
- An independent count can confirm a result for the records and period you checked.
- Missing records can leave a result **Unverified**. A missing value does not mean zero.
- Sign-in is optional. An example app name does not authorize access to that app.
- Approval covers the selected definition. New tracking, code changes, publication, and deployment require separate authorization.

The [language guide](skills/web-kpi-system/references/language.md) applies ASD-STE100 Simplified Technical English (STE) to all output. The assistant reports incomplete checks. The skill does not certify STE conformance.

## Developer checks

The assistant uses Python 3 to create the optional file. Viewing and editing the dashboard require only a browser.

1. Give the assistant the [fictional repair case](tests/repairs/review.md) and its 2 data files.
2. Compare its answer with the [expected results and decision checks](tests/review.md).
3. Use the [selection tests](tests/discovery.md) to check other tasks and access limits.
4. Use the [dashboard checks](tests/dashboard.md) to test file creation, editing, saving, and privacy.

Keep the expected results out of the assistant’s test session. [Report a problem safely](docs/HELP.md#how-do-i-report-a-problem-safely).

## Credits

[David Gorman](https://www.linkedin.com/in/davidlgorman/) created Web KPI System and [Web Style System](https://github.com/ThoseGormans/web-style-system).

The illustration adapts the Web Style System design. The Venmo image comes from the same project. The [asset license](docs/assets/LICENSE) covers those 2 files only.

## Buy me a coffee

If Web KPI System helped you check a dashboard, you can [buy me a coffee on Venmo](https://venmo.com/u/BeastISNT). Thank you for supporting my work.

<a href="https://venmo.com/u/BeastISNT"><img src="docs/assets/venmo.jpg" alt="Venmo QR code for David Gorman, @BeastISNT" width="240"></a>
