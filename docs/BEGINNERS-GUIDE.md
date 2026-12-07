# Owner’s guide

[Overview](../README.md) · [Installation](INSTALL.md) · [Worked example](EXAMPLE.md) · [Dashboard guide](DASHBOARD.md)

You built your site or app on your own. How will you know if people can finish what they came to do?

**Start with the project you have.** You can use this skill without a dashboard, an analytics service, or a list of things to measure.

A key performance indicator (KPI) measures progress toward a goal. The assistant helps you choose measures, add them to your app, and test what users see.

## Start the guided review

1. [Install the skill](INSTALL.md).
2. Open your project in Codex.
3. Send this request.

> Use $web-kpi-system for Phase 1. Help me decide what my app should track. Use the local project and fictional test records.

If you have not described the app, the assistant starts with this question.

> What type of app did you build, and what do people use it to do?

You can answer in 1 sentence. For example, “I run a store that sells books online and takes paid orders for collection.”

The assistant uses your answer to select the types of KPIs to investigate. It then checks the pages, code, and sources you permit. If you already described the app, it uses that answer.

## Read your phase 1 findings

**Phase 1 defines what the app should track and audits what it tracks today.** You can request this phase on its own.

| File | What you learn |
| --- | --- |
| `KPI-FINDINGS.pdf` | The illustrated report in Portable Document Format (PDF) shows existing tracking and the first measures recommended for your app. |
| `KPI-REGISTER.md` | The register records each KPI by category, its counting rule, relevant pages, source, coverage, and implementation steps. |

The findings identify which recommendations already work, which need a change, and which need more evidence. Each recommendation states its name, purpose, definition, unit, period, audience, source, planned page change, and a test.

Start with the high-level results. For example, a store might need these measures.

| Measure | Suggested definition | Page and implementation idea |
| --- | --- | --- |
| Paid orders | Count distinct orders with confirmed payment during the selected week. | Show the total on the owner’s Orders page. Use settled payments linked to order identifiers. |
| Time since a cart changed | For each open cart, measure hours since its last customer change at the cutoff. | On the owner’s Carts page, group carts by idle time. Exclude ordered, cancelled, and expired carts. |
| Active and inactive customers | Within eligible customer accounts, count each account once. Active accounts performed a qualifying action during the period. Inactive accounts performed none. | Show both counts on the owner’s Customers page. Use eligible accounts and complete activity history for the same period. |

These pages and rules are examples. The assistant checks your actual screens and roles before it names an implementation target. If a page or field is missing, it marks the change as proposed.

For a focused review, ask **Expand cart inactivity on my Carts page. Compare idle time by item count and checkout state.** You choose which detailed measures to add under the original KPI.

You receive page-specific draft prompts to use after approval. Find them in the register or in `KPI-IMPLEMENTATION-PROMPTS.md`. Each prompt names the KPI version, page, role, calculation, source, changes, and expected test result.

Open the [fictional booking report](../examples/booking-findings.pdf) for an example. If export is restricted, the assistant shows only permitted information. See [help with incomplete reports](HELP.md#where-are-my-phase-1-findings).

## From a feature to your first KPI

Suppose you built an online store and pack the orders yourself. Your question is **How many paid orders still need to ship?**

| Phase | What you and the assistant do |
| --- | --- |
| 1. Define and audit | Locate payment, cancellation, and shipment records. Propose **Paid orders awaiting shipment** on the owner’s Orders page. Show the existing coverage and how to calculate it. |
| 2. Review and approve | Choose whether to include partially shipped orders. Approve the exact rule, affected page, and permitted audience. |
| 3. Implement | With permission to edit the app, use the approved prompt. Add the server calculation and show the total on Orders. |
| 4. Validate | Check the total against an independent count. Test partial shipments, missing records, and access from another account. Fix and retest confirmed defects. |
| 5. Release for user testing | Authorize the tested version and destination. Verify the release there. Open Orders as the permitted user and compare the result with the expected count. |
| 6. Offer a sample dashboard | Choose whether you want an editable sample. If you do, select a name and display. The guide explains how to connect your data. |

Suppose 5 fictional customers paid for 1 order each. You shipped 2 orders in full and cancelled 1. Of the remaining 2 orders, you shipped 1 in part.

If you include partial shipments, the expected count is **2 orders awaiting shipment**. If you exclude them, it is **1**.

To find all the goods you still need to pack, include partial shipments. Check those 2 orders in the order list. If shipment status is unknown, label the result **Unknown** until the records support a count.

You can also [follow a store review](STORE-WALKTHROUGH.md) for carts, orders, and customer activity.

## Choose a shorter review

| Your goal | Request to copy into Codex |
| --- | --- |
| Get the findings only | Use $web-kpi-system for phase 1 only. Use local code to recommend high-level KPIs. Stop after the PDF and register. |
| Learn how the skill works | Explain $web-kpi-system with a fictional example. Do not open an application. |
| Check existing reports | Use $web-kpi-system to audit the reports in this local project. Stop after the findings. |
| Review code only | Use $web-kpi-system to trace the daily count through this project’s code. Do not sign in. |
| Get ideas first | Use $web-kpi-system to suggest what I should measure from these notes. Stop after the proposal. |
| Check 1 approved rule | Use $web-kpi-system to verify the approved daily request count against the attached fictional records. |

If you already have a KPI list, go to [Create an editable dashboard](#create-an-editable-dashboard). For a local plan or draft, say which phases you want. The assistant records pending decisions and skips unrequested changes.

## Choose how to inspect the application

Sign-in through the graphical user interface (GUI) is optional. You can use code, supplied images, or notes without signing in.

> Use $web-kpi-system to audit the local test app in this project. Compare the manager’s dashboard with the code for the same version. Use only the authorized test session.

If you must sign in, use the project’s secure browser procedure. Keep passwords, codes, and session data out of chat. Remove personal information from images and files.

An existing session or a simulated sign-in cannot verify a new sign-in with the real provider. If access is unavailable, the assistant continues with the permitted evidence.

## Read the proposal

Review the proposed rules from phase 1 in phase 2. Compare the current and proposed result for each affected page. You can start with 1 measure.

The assistant records each KPI's source as it examines the project. It looks for evidence in databases, file storage, logs, and reports. It marks the source **Traced**, **Partial**, or **Unknown**.

The [inventory example](../examples/inventory-guide.md) shows how the assistant uses these findings. It can count 3 active items, but it cannot confirm successful exports.

Check 3 things before you choose a rule.

1. Check which records count, including retries and exclusions.
2. If a current rule exists, compare both results for the same records.
3. Check whether the change affects comparisons with earlier periods.

In the [repair example](EXAMPLE.md), 6 event records represent 5 button presses. The service saved 2 new requests that day. For staffing, count the saved requests to measure incoming work.

A **Match** applies only to the evidence and rule checked. A **Difference** identifies a conflict. **Unverified** means the available evidence cannot settle the check.

## Answer a decision

For a new measure, check what the rule includes and excludes. You can ask **What would change if I counted this another way?**

Use the decision number, rule version, and scope from the proposal. These replies apply to [decision D-01](EXAMPLE.md#pending-decision-d-01) in the repair example. W1 counts event rows and W2 counts saved requests.

| Choice | Example reply | Effect |
| --- | --- | --- |
| **Keep** | For D-01, keep W1 on the website and W2 in the app. | Retains both current rules. |
| **Approve** | For D-01, approve W2, version 1, for both staffing reports. | Applies the same rule to both reports in the plan. |
| **Revise** | Revise D-01 to group requests by draft date. Show both results. | Leaves the choice open for review. |
| **Defer** | Defer D-01 until we have the missing records. | Leaves the choice outside the approved scope. |
| **Reject** | Reject the proposed change in D-01. | Excludes the change and preserves the current evidence. |

You can keep a label if its formula is unknown. The formula remains unapproved. Asking to see another calculation leaves an approved rule in effect.

In phase 2, the assistant records each decision against the rule version, page, audience, and scope.

To proceed, say **Implement the approved Orders change locally and run the phase 4 checks**. To stop, say **Save my approved plan**. In phase 5, authorize the exact release and user-test destination.

## Create an editable dashboard

In phase 6, the assistant asks whether you want a sample dashboard based on the phase 1 findings. Choose **Build now** or **Finish**. If you already asked for a local sample, it uses that choice.

You can also request a draft directly from a saved plan or list. The direct route requires no app change or release.

> Use $web-kpi-system. Create an editable dashboard from my KPIs. Use suggested settings.

**Use suggested settings** lets the assistant build a local copy from the findings. If access is unclear, it asks before including private totals. To choose the settings yourself, omit that sentence.

The assistant suggests a name, measures, and a display. It skips questions you already answered. It asks about 1 remaining choice at a time.

Choose **Numbers**, **Charts**, or **Both**. Start with **Numbers** if you have only 1 period. A chart shows results for 2 to 12 comparable periods.

If you choose the phase 6 sample, you receive 2 private files.

| File | How to use it |
| --- | --- |
| `KPI-dashboard.html` | Open the dashboard offline in your browser. [Edit and save a copy](DASHBOARD.md#edit-and-save-a-copy). |
| `IMPLEMENTATION.md` | Find each KPI's source, checks, and next action, even for an offline copy. See the [implementation guide](IMPLEMENTATION.md). |

Building the file leaves your rule decisions unchanged. The offline file does not update automatically.

To plan live updates, tell the assistant where you want to run the dashboard. Connecting data or deploying the dashboard needs separate authorization.

To try **Numbers**, **Charts**, and **Both**, open the [store or service example](CHART-EXAMPLES.md#change-what-you-see).

## Stop and resume

Say **stop** or **quit** to pause any review. The assistant records the mode, step, version, scope, and next task.

Keep the findings, register, prompts, decisions, tests, release record, and `STATUS.md` in your private review folder. If you cannot save files, ask the assistant to record only permitted findings and the next step in chat.

To continue in a new chat, provide the private review folder or the saved status from the conversation. For earlier versions, see [how the phase numbers changed](HELP.md#my-saved-instructions-use-the-earlier-phase-numbers).

> Use $web-kpi-system to resume this review from the saved status. Check whether the evidence changed. Continue with the next unfinished task in the same mode.
