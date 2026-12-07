# Web KPI System

## Overview

**Did you build a website or app without deciding what to track?** Web KPI System helps you choose key performance indicators (KPIs) and add them to the pages where you need them. A KPI measures progress toward a goal.

Start with one question. **What type of app did you build, and what do people use it to do?**

Suppose you run an online store on your own. You want to count idle carts, paid orders, and active customer accounts. The skill checks what your store already records and recommends a short list of measures.

For each KPI, you get a name, a definition, the page where it belongs, and instructions for implementing it. You choose which changes to make. You can request a sample dashboard after testing the changes.

[Start your review](#start-a-review) · [Read the store walkthrough](docs/STORE-WALKTHROUGH.md) · [See the store's Phase 1 PDF](examples/store-findings.pdf)

<p align="center"><img src="docs/assets/six-phases.png" alt="Six phases. Define and audit, review and approve, implement, validate, release for user testing, then offer a sample dashboard." width="1040"></p>

<a id="the-5-phases-of-a-guided-review"></a>

## The 6 phases

| Phase | What you receive or decide |
| --- | --- |
| **1 · Define and audit** | An illustrated findings report, an inventory of existing KPIs, and recommended high-level KPIs by category. Each recommendation includes its source, page, implementation prompt, and test. |
| **2 · Review and approve** | Review 1 decision at a time. Choose the rule, page, audience, and changes you want implemented. |
| **3 · Implement in the app** | The assistant applies the approved prompts to the designated pages and data sources. |
| **4 · Validate and fix bugs** | Compare each result with an independent calculation. Test the page, permissions, and missing data. Fix confirmed errors and repeat the checks. |
| **5 · Release for user testing** | Publish the tested version to the environment you authorize. You receive the pages to test and the expected results. |
| **6 · Offer a sample dashboard** | Choose whether you want one. If you do, select the name and display. Get an editable dashboard and a private connection guide. |

## Start a review

1. [Install the skill](docs/INSTALL.md).
2. Open your project in Codex.
3. Send this request.

> Use $web-kpi-system. Help me choose what to track. Ask what my app does, then use my local project files for phase 1.
>
> Show me what I already measure and which high-level KPIs you recommend. Tell me where each KPI belongs and how to add it.

If you already described the app, the assistant uses your answer. It can start with permitted notes or screenshots when code is unavailable. It marks any unconfirmed pages, rules, or data sources.

In Claude Code, use `/web-kpi-system`. For another assistant, supply the [complete skill folder](skills/web-kpi-system/).

## How the skill selects KPIs

The assistant uses the app type to decide what to investigate. It checks each candidate against the available screens, code, stored records, and reports.

| App type | Examples to investigate |
| --- | --- |
| Online store | Open carts, cart age, cart idle time, paid orders, and active or inactive customer accounts |
| Subscription or advertising service | Paying subscriptions, subscription fees collected, and ad payments after refunds |
| Service app | Open work, overdue jobs, first response time, and completed visits |
| Household inventory | Active items, photo or receipt coverage, and readable exports |

A cart can be 3 days old and still have a shopper edit from 5 minutes ago. Age uses its creation time. Idle time uses the last qualifying shopper action.

In the [store walkthrough](docs/STORE-WALKTHROUGH.md), 2 open carts have been idle for 5 and 30 hours. Under a proposed 24-hour rule, the owner sees **1 idle cart**. You choose the threshold that fits your store.

## What you receive

| Phase | Output | How to use it |
| --- | --- | --- |
| 1 | `KPI-FINDINGS.pdf` | See the app description, audit, sources, and recommended measures before approving changes. |
| 1 | `KPI-REGISTER.md` | Find each KPI by its identifier and version. Check its formula, page, source, implementation steps, and acceptance test. |
| 1 | Draft implementation prompts | Copy a prompt from the register or `KPI-IMPLEMENTATION-PROMPTS.md`. It identifies the exact page, rule, and work proposed. |
| 2 | Decision history | See the rules and page changes you approved, deferred, revised, or rejected. |
| 3–5 | Change record, test results, and release handoff | Trace each approved KPI to its implementation, checks, and user test page. |
| 6 | `KPI-dashboard.html` and `IMPLEMENTATION.md` | Open the sample offline. Use the private guide to check results or plan a live connection. |

Compare the [booking report](examples/booking-findings.pdf) with its [register and prompts](examples/booking-register.md). The booking site has confirmation records and no existing KPI dashboard.

### Expand a KPI on one page

> Expand idle carts on the Carts page. Show time since the last shopper change in 3 groups.

The assistant keeps the high-level measure and proposes the extra detail for that page. You can limit the breakdown by reader, interval, or filter. A changed definition gets a new version for review.

## Create a dashboard you can keep

In phase 6, choose **Numbers**, **Charts**, or **Both**. The assistant suggests a name, measures, and dates from the findings. You can also request a local draft directly from known KPIs.

Open the file in your browser. Select **Edit dashboard**, make your changes, and select **Apply changes**. Select **Save a copy** to keep the new version.

Charts need 2 to 12 comparable periods. **Details** shows the original value and rule. A number you enter stays **Unverified**.

## Put the dashboard online

The private guide explains how each selected KPI uses the databases, logs, files, or APIs found in phase 1. It includes the server read, access limits, update schedule, and test. The [implementation guide](docs/IMPLEMENTATION.md) explains hosting, connections, and protected server settings.

The app release in phase 5 covers the approved KPI changes. You choose separately whether to host or connect a phase 6 sample.

## Try a dashboard with charts

1. Download the [complete ZIP](https://github.com/ThoseGormans/web-kpi-system/archive/refs/heads/main.zip).
2. Extract the ZIP.
3. Open `examples/store.html` or `examples/service.html` in your browser.

Both examples use 6 months of fictional records. See the [chart guide](docs/CHART-EXAMPLES.md) for the calculations.

## See where each number comes from

The [inventory review](tests/inventory/review.md) follows a household from its current reports to a sample dashboard. Compare the [Phase 1 report](examples/inventory-findings.pdf) with the [private dashboard guide](examples/inventory-guide.md). The example uses fictional Cosmos DB records, a storage list, and an export log.

In the [repair example](docs/EXAMPLE.md), a website reports 6 requests, but the service saved 2. Follow the saved records to find which number supports the staffing decision.

## Find the help you need

| I want to… | Open this guide |
| --- | --- |
| Choose my first KPI | [Owner's guide](docs/BEGINNERS-GUIDE.md) |
| Install or update the skill | [Installation](docs/INSTALL.md) |
| See an implementation prompt for a store | [Store walkthrough](docs/STORE-WALKTHROUGH.md) |
| Review which pages and sources the assistant can inspect | [Access and evidence](skills/web-kpi-system/references/investigation.md) |
| Implement, validate, or release approved changes | [Delivery procedure](skills/web-kpi-system/references/delivery.md) |
| See the optional dashboard questions | [Phase 6 questionnaire](skills/web-kpi-system/references/phase-6.md) |
| Edit a dashboard or get new totals | [Dashboard guide](docs/DASHBOARD.md) |
| Check a missing result or resume a review | [Help and troubleshooting](docs/HELP.md) |

## What the review can confirm

The review covers the evidence you permit the assistant to examine. A missing result stays **Unknown**. The report records any inspection limits.

The [language guide](skills/web-kpi-system/references/language.md) applies ASD-STE100 Simplified Technical English (STE) to the output. The skill reports incomplete language checks.

## Developer checks

The bundled builders use Python 3. The PDF builder also uses ReportLab. You can read the report and edit the dashboard in a browser.

- [Check the review and Phase 1 report](tests/review.md).
- [Test KPI selection and access limits](tests/discovery.md).
- [Check dashboard creation and privacy](tests/dashboard.md).
- [Repeat the inventory calculations](tests/inventory/review.md#repeat-the-local-check).
- [Report a problem safely](docs/HELP.md#how-do-i-report-a-problem-safely).

## Credits

[David Gorman](https://www.linkedin.com/in/davidlgorman/) created Web KPI System and [Web Style System](https://github.com/ThoseGormans/web-style-system). The [asset license](docs/assets/LICENSE) covers the original repair illustration and the Venmo image.

## Buy me a coffee

If this skill helped you choose what to track, you can [buy me a coffee on Venmo](https://venmo.com/u/BeastISNT).

<a href="https://venmo.com/u/BeastISNT"><img src="docs/assets/venmo.jpg" alt="Venmo QR code for David Gorman, @BeastISNT" width="240"></a>
