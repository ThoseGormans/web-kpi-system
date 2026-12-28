# Web KPI System

**You built an app. Find out whether people can do what they came to do.**

> Use $web-kpi-system to help me understand how my app is doing.

## Overview

A key performance indicator (KPI) is a number that helps you make a decision. For a booking app, start with confirmed bookings. If one member signs in three times, you have three sign-ins and one account signing in. Neither tells you whether the member booked a class.

The assistant checks what your app does and what its records can prove. Pick **Essential** for a few key numbers, **Recommended** for a wider view or **Custom** to add or remove measures. You can also review one at a time.

| Phase | What you get |
| --- | --- |
| 1. Discover | A starter set for your app and a checked report to approve |
| 2. Design | A plan for reading, storing and updating each number, including gaps and costs |
| 3. Implement | Approved changes to tracking and calculations |
| 4. Validate | A comparison with independent counts and tests for missing or repeated records |
| 5. Release | A tested version for the environment you authorize, with recovery steps |
| 6. Dashboard | A view tailored to the decisions you make most often |

You can stop after the recommendations or resume later. Your report and register stay private. You approve the report before Design. You decide which changes to make and where to release them.

[Start your review](#start-a-review) · [Earlier Phase 1 report for a fictional booking app](examples/booking-findings.pdf) · [Read the store walkthrough](docs/STORE-WALKTHROUGH.md)

<p align="center"><img src="docs/assets/six-phases.png" alt="Define selected KPIs and approve the report. Choose which changes to make. Implement, validate, release for testing, then choose an optional dashboard." width="1040"></p>

## Companion skills

<p align="center"><img src="docs/assets/companion-skills.svg" alt="Three companion skills: Style for a consistent interface, KPI for useful measures, and Test for page and API test planning. Test execution is in development." width="1040"></p>

Build a consistent application, choose useful measures, and plan its quality checks with these companion skills.

| Skill | What it helps you do |
| --- | --- |
| [Web Style System](https://github.com/ThoseGormans/web-style-system) | Define and approve a visual standard, audit pages, and compare implemented changes with the approved design. |
| [Web KPI System](https://github.com/ThoseGormans/web-kpi-system) | Choose and define useful KPIs, check their supporting evidence, and optionally create a dashboard. |
| [Web Test System — in development](https://github.com/ThoseGormans/web-test-system) | Discover page and API test plans with positive and negative cases. Playwright execution and final QA reporting are planned. |

Use each skill independently or combine their workflows as your project needs. Each retains its own scope and approvals. Private companion repositories require GitHub access.

<a id="the-5-phases-of-a-guided-review"></a>

## The 6 phases

| Phase | What you receive or decide |
| --- | --- |
| **1 · Define and audit** | Review one suggestion at a time. Define the KPIs you select. Check the final PDF and register, then approve the report version or request a correction. |
| **2 · Review and approve** | Use the approved definitions to choose which changes to make. The assistant uses your earlier answers. |
| **3 · Implement in the app** | The assistant makes the approved changes in your local app. |
| **4 · Validate and fix bugs** | Compare each result with a separate count or calculation. Test who can see it and what happens with missing data. Fix errors and test again. |
| **5 · Release for user testing** | Choose where users will test the app. Authorize the release. You receive the pages to open and the results to expect. |
| **6 · Offer a sample dashboard** | Choose whether to build a sample. If you want one, choose a name and a display. You receive an editable dashboard and a guide to connecting your data. |

## Start a review

<p align="center"><img src="docs/assets/kpi-usage.svg" alt="Web KPI workflow: define KPIs, choose changes, implement, validate, authorize release, and optionally create a dashboard." width="1040"></p>

**From a question to a measure you can use.** Define the KPI, check its evidence and choose the next step.

1. [Install the skill](docs/INSTALL.md).
2. Open your project in Codex or Claude Code.
3. Choose the request for your assistant.

**Codex**

> Use $web-kpi-system to help me understand how my app is doing. Recommend a starter set.

**Claude Code**

```text
/web-kpi-system Help me understand how my app is doing. Recommend a starter set.
```

If you already described the app, the assistant uses your answer. It can start with permitted notes or screenshots when code is unavailable. It marks any unconfirmed pages, rules, or data sources.

For Claude on the web, upload the skill ZIP. On GitHub, open the file and select **Download raw file**. [Skill ZIP](downloads/web-kpi-system.zip) · [Setup instructions](docs/INSTALL.md)

## How the skill selects KPIs

The assistant checks what people came to do and how your app records success. It researches general app health and your main tasks, including useful measures your dashboards do not show. It checks the findings against the screens, code, and records you share.

Phase 1 lists the existing dashboards and alerts it finds for your website, app services, and iOS app. It checks common measures such as sign-ins, completed tasks, and iOS crashes. For apps that use HTTP, it offers **5xx server errors** and **403 access denials** as separate choices.

You can decline either measure. The review stays at the application layer. It also checks null-reference errors and events labeled `FATAL` or `SEVERE`. [Review your web and iOS dashboards](docs/BEGINNERS-GUIDE.md#review-your-web-and-ios-dashboards)

For example, a search can receive a successful server response while the user still sees a loading screen. The skill looks for evidence that the right results became usable. It reports gaps and recommends measures that support a decision. [Performance and reliability guide](skills/web-kpi-system/references/performance.md)

| App type | Examples to investigate |
| --- | --- |
| Online store | Open carts, cart age, cart idle time, paid orders, and active or inactive customer accounts |
| Subscription or advertising service | Paying subscriptions, subscription fees collected, and ad payments after refunds |
| Service app | Open work, overdue jobs, first response time, and completed visits |
| Household inventory | Active items, photo or receipt coverage, and readable exports |

A shopper created a cart 3 days ago and last added a book 5 minutes ago. The cart is 3 days old, with 5 minutes of idle time.

If you choose individual review, the first card explains why the measure matters for your next decision. For inventory setup, you might count new households that saved their first item. If customers report missing exports, you might check how many export requests produced a readable file.

Each card has a number such as **dc01**. It shows what counts, who needs the result, a fictional example, and any gaps in the records.

The assistant asks **“Do you want to define this KPI?”** Choose **No** to set it aside. Choose **Yes** to define it one question at a time. [Sample conversation](docs/BEGINNERS-GUIDE.md#read-your-phase-1-findings)

In the [store walkthrough](docs/STORE-WALKTHROUGH.md), 2 open carts have been idle for 5 and 30 hours. Under a proposed 24-hour rule, the owner sees **1 idle cart**. You choose the threshold that fits your store.

## What you receive

| Phase | Output | How to use it |
| --- | --- | --- |
| 1 | `KPI-FINDINGS.pdf` | See how each selected KPI works today, how the dashboard should get its data, and how much history it can show. |
| 1 | `KPI-REGISTER.md` | Use the card number to find the rule, source fields, checks, and draft prompt. See declined cards separately. |
| 1 | Draft implementation prompts | Copy a prompt from the register or `KPI-IMPLEMENTATION-PROMPTS.md`. It identifies the exact page, rule, and work proposed. |
| 2 | Decision history | See which rules and changes you approved or set aside. |
| 3–5 | Change record, test results, and release details | Find what changed and which pages to test. |
| 6 | `KPI-dashboard.html` and `IMPLEMENTATION.md` | Open the sample offline. Use the private guide to test results or plan a live connection. |

The fictional shop uses gateway logs to count service errors and SQL Server to count orders. It reads customer activity from Cosmos DB. Records in Blob Storage confirm which files finished processing.

All four KPIs appear on one dashboard. Each has its own collection method, refresh time, and checks. [Example report](examples/multi-source-findings.pdf) · [KPI register](examples/multi-source-register.md) · [Open the sample dashboard](examples/multi-source.html) · [Implementation guide](examples/multi-source-guide.md)

For a shorter example, see how one operator could keep a year of service error counts. [Fictional HTTP 503 report](examples/http-503-findings.pdf) · [Matching register](examples/http-503-register.md)

The fictional class owner wants to know how many bookings people finish. The booking report preserves an earlier interview. Its first card omits the reason for starting with that KPI. [Booking report](examples/booking-findings.pdf) · [Matching register and prompts](examples/booking-register.md) · [Current first-card example](docs/BEGINNERS-GUIDE.md#read-your-phase-1-findings)

Run the Cedar Classes example to see the owner’s weekly booking count and source freshness. [Local weekly booking summary](docs/CEDAR.md)

### Expand a KPI on one page

> Expand idle carts on the Carts page. Show time since the last shopper change in 3 groups.

The assistant keeps the high-level measure and proposes the extra detail for that page. You can limit the breakdown by reader, interval, or filter. A changed definition gets a new version for review.

## Choose where to keep your numbers

Use existing records when they prove the result. A database can show current bookings. A sign-in log can show previous visits. For a longer trend, you might keep small daily summaries after the log expires. The assistant checks access, cost and missing history with you before suggesting changes.

[Follow a booking from its log to a dashboard](docs/STUDIO.md) · [Read the storage guide](skills/web-kpi-system/references/data-plan.md)

## Create a dashboard you can keep

In phase 6, choose **Numbers**, **Charts**, or **Both**. The assistant suggests a name, measures, and dates from the findings. You can also request a local draft directly from known KPIs.

Open the file in your browser. Select **Edit dashboard**, make your changes, and select **Apply changes**. Select **Save a copy** to keep the new version.

Charts need 2 to 12 comparable periods. **Details** shows the original value and rule. A number you enter stays **Unverified**.

## Put the dashboard online

Your private guide identifies the source your server needs to read for each KPI. It also tells you who can see the result and how to test it. See the [implementation guide](docs/IMPLEMENTATION.md).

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

Run `python -B tests/test_refresh.py` for the daily SQLite and JSON checks. The bundled builders use Python 3. The PDF builder also uses ReportLab. You can read the report and edit the dashboard in a browser.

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
