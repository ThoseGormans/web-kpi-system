# Web KPI System

## Overview

**Did you build a website or app without deciding what to track?**

Web KPI System is for people who build and run a site or app on their own. It helps you choose your first key performance indicators (KPIs) and build a dashboard you can edit. A KPI measures progress toward a goal.

Suppose you built a booking form. How often does a booking attempt end in a confirmation? Should you spend time improving the form?

If your app saves each booking and its confirmation date, you can start with **confirmed bookings per week**. To measure the completion rate, you need to count all attempts and identify which ones succeeded. The skill shows you what you can measure today and what to record next.

**You can start without a KPI list, an analytics service, or an existing dashboard.** Tell the assistant which local files it may examine, or describe what people use your app to do.

In **Phase 1**, you get a private illustrated report in Portable Document Format (PDF). In **Phase 5**, you get an editable dashboard and a guide to update it.

[Start your first review](#start-a-review) · [See the Phase 1 PDF](examples/booking-findings.pdf) · [Try a sample dashboard](#try-a-dashboard-with-charts)

## Start a review

1. [Install the skill](docs/INSTALL.md).
2. Open your project in Codex.
3. Copy this request.

> Use $web-kpi-system for a full review and build. I built this app on my own. I have no dashboard and do not know what to track.
>
> Use only local code and test records. Show me the Phase 1 PDF first. Then suggest what to track and what I could do if each result changes.
>
> Ask me about 1 decision at a time. Build a private offline dashboard. Show me how to check and update each number.

In Claude Code, start with `/web-kpi-system`. For another assistant, give it the [complete skill folder](skills/web-kpi-system/).

To see a draft first, replace the last paragraph with **Use suggested settings and leave the rules pending**. If you already have a KPI list, [start with the dashboard](#create-a-dashboard-you-can-keep).

## How the skill selects KPIs

The assistant follows a task from the website or app to the record that confirms success. It checks what you already measure. Then it recommends a few KPIs by category and explains which one to start with.

| If you built… | A question worth asking | A possible first KPI |
| --- | --- | --- |
| An online store | How often do buyers finish checkout? | Percentage of eligible checkouts with a confirmed payment |
| A household inventory app | How complete are the photo records? | Percentage of active items with a stored photo |
| A repair service | How much work is past its deadline? | Number of overdue open jobs |
| A subscription service with ads | Which source brought in less money this month? | Subscription fees and ad payments after refunds, shown separately |

These are [starting rules](skills/web-kpi-system/references/selection.md). Your app can support several tasks. For other tasks, the assistant can research possible measures unless you request local evidence only.

## The 5 phases of a guided review

1. **Examine.** Read the illustrated findings. See what people do, what the app saves, and which KPIs already exist.
2. **Define.** Suggest measures by category. Explain what each one counts and how you could use it.
3. **Decide.** Review 1 counting rule at a time. Keep, approve, revise, defer, or reject it.
4. **Verify.** Check the results against the available records. Review missing evidence before you approve the plan.
5. **Build.** Choose a dashboard name, audience, and display. Get an editable dashboard and a private implementation guide.

A **full review and build** includes all 5 phases. A **guided review** lets you finish with the plan or continue to the build. Say **stop** to pause or **resume** to continue.

To get the findings before you decide what to track, say **Phase 1 only**. The assistant gives you the report and the matching KPI register. It stops before proposing any new KPIs.

## What you receive

| File | How you use it |
| --- | --- |
| `KPI-FINDINGS.pdf` | Follow each task from the user action to the saved result and any existing report. See what remains unknown. |
| `KPI-REGISTER.md` | Check the evidence behind the PDF. Later versions compare existing and proposed measures by category. |
| `KPI-dashboard.html` | Open it in your browser. Choose **Numbers**, **Charts**, or **Both**. |
| `IMPLEMENTATION.md` | Find each KPI’s records, calculation, update steps, and tests. See what to do if a source is missing. |
| `DASHBOARD-PLAN.md` | Review the layout, suggested actions, and choices you made. |
| `STATUS.md` | Continue where you stopped. |

Compare the [booking report](examples/booking-findings.pdf) with its [register](examples/booking-register.md). This fictional site has no existing dashboard.

The assistant creates files only where you may keep a copy. If it cannot create or inspect the PDF, it tells you. Keep private reports outside the skill folder and out of Git.

## Create a dashboard you can keep

If you already know what to track, ask **Build a dashboard from my KPI list**. Otherwise, use the findings from your review.

1. Open `KPI-dashboard.html` in your browser.
2. Select **Edit dashboard**.
3. Change the title, display, layout, or measures in view.
4. Select **Apply changes**.
5. Select **Save a copy**.
6. Open the download to check your changes.

Charts need 2 to 12 comparable periods. **Details** shows the original values, rule, and source. A number you enter stays **Unverified**.

The file works offline and does not update automatically. Hidden measures stay in the file. See [how to edit and refresh your dashboard](docs/DASHBOARD.md).

## Put the dashboard online

The private guide explains how to use the sources found during the review. They can include database records, logs, stored files, or reports.

You can keep the offline file, host a private report, or add live updates inside your app. The [implementation guide](docs/IMPLEMENTATION.md) explains access checks, server settings, secret storage, and release tests.

Building the file leaves your app unchanged. New tracking, connections, secret changes, and deployment each need separate authorization.

## Try a dashboard with charts

The [store and service examples](docs/CHART-EXAMPLES.md) use 6 months of fictional records. You can try them without installing the skill.

1. Download the [complete ZIP](https://github.com/ThoseGormans/web-kpi-system/archive/refs/heads/main.zip).
2. Extract the ZIP.
3. Open `examples/store.html` or `examples/service.html` in your browser.

The ZIP contains the skill, guides, and examples. You do not need it to open a dashboard the assistant built for you.

## See where each number comes from

Open `examples/inventory.html` to see a dashboard for 1 household. All 3 active items have photo links. Only 2 have matching files in household storage.

Follow [all 5 phases of the inventory review](tests/inventory/review.md). Compare the [Phase 1 findings](examples/inventory-findings.pdf) with the [Phase 5 implementation guide](examples/inventory-guide.md). The example uses fictional Cosmos DB records, a storage list, and an export log.

### Why check what the app saved?

In the [repair service example](docs/EXAMPLE.md), the website reports 6 new requests. The app saved only 2 that day. The example shows how to tell a button press from a saved request.

<p align="center"><img src="docs/assets/hero.svg" alt="The website counts 6 event rows. These rows represent 5 button presses. The app counts 2 saved requests." width="1040"></p>

## Find the help you need

| I want to… | Open this guide |
| --- | --- |
| Choose my first KPI | [From a feature to your first KPI](docs/BEGINNERS-GUIDE.md#from-a-feature-to-your-first-kpi) |
| Install or update the skill | [Installation](docs/INSTALL.md) |
| See what the assistant will ask | [Dashboard questions](skills/web-kpi-system/references/phase-5.md#ask-1-question-at-a-time) |
| Choose what the assistant may inspect | [Code, screens, and optional sign-in](docs/BEGINNERS-GUIDE.md#choose-how-to-inspect-the-application) |
| Edit a dashboard or get new totals | [Dashboard guide](docs/DASHBOARD.md) |
| Connect a data source | [Implementation guide](docs/IMPLEMENTATION.md) |
| Understand missing data or different totals | [Help and troubleshooting](docs/HELP.md) |
| Continue an earlier review | [Stop and resume](docs/BEGINNERS-GUIDE.md#stop-and-resume) |

## What the review can confirm

The assistant can check results only against evidence you permit it to examine. A missing result stays **Unknown**. A [traced source](docs/IMPLEMENTATION.md#find-the-source-of-a-kpi) alone cannot confirm a live connection or an approved counting rule.

The [language guide](skills/web-kpi-system/references/language.md) applies ASD-STE100 Simplified Technical English (STE) to the output. The skill reports incomplete checks and does not certify STE conformance.

## Developer checks

The bundled builders use Python 3. The PDF builder also uses ReportLab. You need only a browser to read the report and edit the dashboard.

- [Test the review](tests/review.md) with the [fictional repair records](tests/repairs/review.md).
- [Check the Phase 1 report](tests/review.md#check-the-phase-1-report).
- [Check KPI selection and access limits](tests/discovery.md).
- [Check dashboard creation, editing, and privacy](tests/dashboard.md).
- [Repeat the inventory calculations](tests/inventory/review.md#repeat-the-local-check).
- [Report a problem safely](docs/HELP.md#how-do-i-report-a-problem-safely).

## Credits

[David Gorman](https://www.linkedin.com/in/davidlgorman/) created Web KPI System and [Web Style System](https://github.com/ThoseGormans/web-style-system).

The illustration adapts the Web Style System design. The Venmo image comes from the same project. The [asset license](docs/assets/LICENSE) covers those 2 files only.

## Buy me a coffee

If this skill helped you build your first dashboard, you can [buy me a coffee on Venmo](https://venmo.com/u/BeastISNT). Thank you for supporting my work.

<a href="https://venmo.com/u/BeastISNT"><img src="docs/assets/venmo.jpg" alt="Venmo QR code for David Gorman, @BeastISNT" width="240"></a>
