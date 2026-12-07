# Web KPI System

## Overview

**Did you build a website or app and leave the dashboard for later?** Web KPI System helps you decide what to track. A key performance indicator (KPI) measures progress toward a goal.

Start with this question. **What do people use your app to do?**

Suppose you run an online store alone. How many carts have had no customer activity since yesterday? The skill uses your store records to suggest KPIs for questions like this.

Open the findings report in Portable Document Format (PDF). Each entry tells you what to count, where to show it, and how to add it. You decide what to change.

[Start your review](#start-a-review) · [Read the store walkthrough](docs/STORE-WALKTHROUGH.md) · [See the store's Phase 1 PDF](examples/store-findings.pdf)

<p align="center"><img src="docs/assets/six-phases.png" alt="Six phases. Define and audit, review and approve, implement, validate, release for user testing, then offer a sample dashboard." width="1040"></p>

<a id="the-5-phases-of-a-guided-review"></a>

## The 6 phases

| Phase | What you receive or decide |
| --- | --- |
| **1 · Define and audit** | Read the PDF to see what your app tracks. Open the register for recommended KPIs by category, with a rule, source, page, prompt, and test for each. |
| **2 · Review and approve** | Decide which rules to use, where to show each result, and who can see it. |
| **3 · Implement in the app** | The assistant makes the approved changes in your local app. |
| **4 · Validate and fix bugs** | Compare each result with a separate count or calculation. Test who can see it and what happens with missing data. Fix errors and test again. |
| **5 · Release for user testing** | Choose where users will test the app. Authorize the release. You receive the pages to open and the results to expect. |
| **6 · Offer a sample dashboard** | Choose whether to build a sample. If you want one, choose a name and a display. You receive an editable dashboard and a guide to connecting your data. |

## Start a review

1. [Install the skill](docs/INSTALL.md).
2. Open your project in Codex or Claude Code.
3. Choose the request for your assistant.

**Codex**

> Use $web-kpi-system for phase 1. Show what my app tracks and what I should add. Give me the findings in a PDF.

**Claude Code**

```text
/web-kpi-system Run phase 1. Show what my app tracks and what I should add. Give me the findings in a PDF.
```

If you already described the app, the assistant uses your answer. It can start with permitted notes or screenshots when code is unavailable. It marks any unconfirmed pages, rules, or data sources.

For Claude on the web, upload the skill ZIP. [Download the skill](https://raw.githubusercontent.com/ThoseGormans/web-kpi-system/main/downloads/web-kpi-system.zip) · [Setup instructions](docs/INSTALL.md)

## How the skill selects KPIs

If the app type is unclear, the assistant asks what type it is. It suggests KPIs for that type. It looks for evidence in the screens, code, records, and reports you share.

| App type | Examples to investigate |
| --- | --- |
| Online store | Open carts, cart age, cart idle time, paid orders, and active or inactive customer accounts |
| Subscription or advertising service | Paying subscriptions, subscription fees collected, and ad payments after refunds |
| Service app | Open work, overdue jobs, first response time, and completed visits |
| Household inventory | Active items, photo or receipt coverage, and readable exports |

A shopper created a cart 3 days ago. Their last change was to add a book 5 minutes ago. The cart is 3 days old and has been idle for 5 minutes.

In the [store walkthrough](docs/STORE-WALKTHROUGH.md), 2 open carts have been idle for 5 and 30 hours. Under a proposed 24-hour rule, the owner sees **1 idle cart**. You choose the threshold that fits your store.

## What you receive

| Phase | Output | How to use it |
| --- | --- | --- |
| 1 | `KPI-FINDINGS.pdf` | Read what the app already tracks and why each suggested KPI matters. |
| 1 | `KPI-REGISTER.md` | Look up each KPI by name or category. Find the rule, version, page, source, steps, and test. |
| 1 | Draft implementation prompts | Copy a prompt from the register or `KPI-IMPLEMENTATION-PROMPTS.md`. It identifies the exact page, rule, and work proposed. |
| 2 | Decision history | See which rules and changes you approved or set aside. |
| 3–5 | Change record, test results, and release details | Find what changed and which pages to test. |
| 6 | `KPI-dashboard.html` and `IMPLEMENTATION.md` | Open the sample offline. Use the private guide to test results or plan a live connection. |

Compare the [booking report](examples/booking-findings.pdf) with its [register and prompts](examples/booking-register.md). The booking site has confirmation records and no existing KPI dashboard.

### Expand a KPI on one page

> Expand idle carts on the Carts page. Show time since the last shopper change in 3 groups.

The assistant keeps the high-level measure and proposes the extra detail for that page. You can limit the breakdown by reader, interval, or filter. A changed definition gets a new version for review.

## Create a dashboard you can keep

In phase 6, choose **Numbers**, **Charts**, or **Both**. The assistant suggests a name, measures, and dates from the findings. You can also request a local draft directly from known KPIs.

Open the file in your browser. Select **Edit dashboard**, make your changes, and select **Apply changes**. Select **Save a copy** to keep the new version.

Charts need 2 to 12 comparable periods. **Details** shows the original value and rule. A number you enter stays **Unverified**.

## Put the dashboard online

The private guide shows where each KPI gets its data. It lists what your server needs to read, who can see the result, and how to test it. See the [implementation guide](docs/IMPLEMENTATION.md).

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
| Find a missing result or resume a review | [Help and troubleshooting](docs/HELP.md) |

## What the review can confirm

The review covers the evidence you permit the assistant to examine. A missing result stays **Unknown**. The report records any inspection limits.

The skill uses ASD-STE100 Simplified Technical English for the PDF, prompts, and dashboard guide. It states which language checks are complete. See the [language guide](skills/web-kpi-system/references/language.md).

## Developer checks

The bundled builders use Python 3. The PDF builder also uses ReportLab. You can read the report and edit the dashboard in a browser.

- [Test the review and Phase 1 report](tests/review.md).
- [Test KPI selection and access limits](tests/discovery.md).
- [Test dashboard creation and privacy](tests/dashboard.md).
- [Repeat the inventory calculations](tests/inventory/review.md#repeat-the-local-check).
- [Report a problem safely](docs/HELP.md#how-do-i-report-a-problem-safely).

## Credits

David Gorman created Web KPI System. Its review process builds on his work on Web Style System. [Author](https://www.linkedin.com/in/davidlgorman/) · [Web Style System](https://github.com/ThoseGormans/web-style-system)

## License and citation

You can use, change, and share this skill under the MIT License. Keep the copyright and license notices with copies or substantial portions of the work. [MIT License](LICENSE)

To credit the project, select **Cite this repository** on GitHub. Citation is optional. [Citation file](CITATION.cff) · [How to cite a specific copy](docs/LICENSING.md)

To suggest a change or report a private issue, use the [contribution guide](CONTRIBUTING.md) or the [security policy](SECURITY.md).

## Buy me a coffee

If this skill helped you choose what to track, you can [buy me a coffee on Venmo](https://venmo.com/u/BeastISNT).

<a href="https://venmo.com/u/BeastISNT"><img src="docs/assets/venmo.jpg" alt="Venmo QR code for David Gorman, @BeastISNT" width="240"></a>
