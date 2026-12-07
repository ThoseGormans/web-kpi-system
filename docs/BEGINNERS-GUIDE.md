# Owner’s guide

[Overview](../README.md) · [Installation](INSTALL.md) · [Worked example](EXAMPLE.md) · [Dashboard guide](DASHBOARD.md)

You can start with the app you built. Describe one thing people use it to do, such as placing an order.

A key performance indicator (KPI) measures progress toward a goal. The assistant helps you choose KPIs, add them to your app, and test what users see.

## Start the guided review

1. [Install the skill](INSTALL.md).
2. Open your project in Codex or Claude Code.
3. Send the request for your assistant.

**Codex**

> $web-kpi-system Start phase 1. Help me choose my first KPIs. Use my local project and fictional test records.

**Claude Code**

> /web-kpi-system Start phase 1. Help me choose my first KPIs. Use my local project and fictional test records.

Use the same skill name at the start of a new chat. In the current review, you can send the requests below as written.

If you have not described the app, the assistant starts with this question.

> What do people use your app to do?

You can answer in 1 sentence. For example, “I run a store that sells books online and takes paid orders for collection.”

If the app type is unclear, the assistant asks what type it is. It uses the pages, code, and records you permit.

## Read your phase 1 findings

**Open `KPI-FINDINGS.pdf` first.** This private report comes in Portable Document Format (PDF). It shows what your app tracks and what the assistant recommends.

Pick one KPI. Read what it measures, where to show it, and what needs to change. Find the records that support the result.

Open `KPI-REGISTER.md` for the full list by category. Each entry gives the rule, unit, period, reader, data source, page, and test.

Start with the high-level results. For example, a store might need these measures.

| Measure | Suggested definition | Page and implementation idea |
| --- | --- | --- |
| Paid orders | Count each order once if its payment settled during the selected week. | On the owner’s Orders page, use the order number to link each payment to its order. |
| Time since a cart changed | For each open cart, count the hours from the last customer change to the report time. | On the owner’s Carts page, group carts by idle time. Exclude ordered, cancelled, and expired carts. |
| Active and inactive customers | Count each eligible account once. An active account had at least 1 qualifying action during the period. An inactive account had none. | Show both counts on the owner’s Customers page. Use activity records that cover the full period. |

The assistant uses the page names and access rules from your app. It marks new pages or fields as proposed changes.

For a focused review, ask **Expand cart inactivity on my Carts page. Compare idle time by item count and checkout state.** You choose which detailed measures to add under the original KPI.

For each page, the assistant writes a prompt with the steps to add the KPI. Find it in the register or in `KPI-IMPLEMENTATION-PROMPTS.md`. Review it before you approve a change.

See the [booking report](../examples/booking-findings.pdf) or [help with incomplete reports](HELP.md#where-are-my-phase-1-findings).

## From a feature to your first KPI

Suppose you built an online store and pack the orders yourself. Your question is **How many paid orders still need to ship?**

| Phase | What you and the assistant do |
| --- | --- |
| 1. Define and audit | Locate payment, cancellation, and shipment records. Propose **Paid orders awaiting shipment** on the owner’s Orders page. Find what the app already counts. |
| 2. Review and approve | Choose whether to include partially shipped orders. Approve the rule, page, and who can see the count. |
| 3. Implement | With permission to edit the app, use the approved prompt. Add the server calculation and show the total on Orders. |
| 4. Validate | Compare the total with a separate count. Test partial shipments, missing records, and access from another account. Fix errors and repeat the tests. |
| 5. Release for user testing | Choose where to test and authorize the release. Open Orders as an authorized user. Compare the result with the expected count. |
| 6. Offer a sample dashboard | Choose whether you want an editable sample. If you do, select a name and display. The guide explains how to connect your data. |

Suppose 5 fictional customers paid for 1 order each. You shipped 2 orders in full and cancelled 1. Of the remaining 2 orders, you shipped 1 in part.

If you include partial shipments, the expected count is **2 orders awaiting shipment**. If you exclude them, it is **1**.

To find all the goods you still need to pack, include partial shipments. Find those 2 orders in the order list. If shipment status is unknown, label the result **Unknown** until the records support a count.

You can also [follow a store review](STORE-WALKTHROUGH.md) for carts, orders, and customer activity.

## Choose a shorter review

| Your goal | What to ask |
| --- | --- |
| Get the findings only | Use local code to recommend high-level KPIs. Stop after the phase 1 PDF and register. |
| Learn how the skill works | Explain the skill with a fictional example. Use the example only. |
| Review existing reports | Audit the reports in this local project. Stop after the findings. |
| Review code only | Trace the daily count through this project’s code. Use code only. |
| Get ideas first | Suggest what I should measure from these notes. Stop after the proposal. |
| Test 1 approved rule | Compare the approved daily request count with the attached fictional records. |

If you already have a KPI list, go to [Create an editable dashboard](#create-an-editable-dashboard). For a local plan or draft, say which phases you want. The assistant records pending decisions and skips unrequested changes.

## Choose how to inspect the application

You can share local code, screenshots, or notes. If you want the assistant to inspect a signed-in page, name the test session it can use.

> Audit the local test app in this project. Compare the manager’s dashboard with the code for the same version. Use only the authorized test session.

If you must sign in, use the project’s secure browser procedure. Keep passwords, codes, and session data out of chat. Remove personal information from images and files.

An existing session or a simulated sign-in cannot verify a new sign-in with the real provider. If access is unavailable, the assistant continues with the permitted evidence.

## Read the proposal

In phase 2, pick 1 KPI. Compare what the page shows today with what the proposed rule would show.

Find where the number comes from. The register names the database, file, log, or report when the assistant can identify it.

In the inventory example, the records show 3 active items. More evidence is needed to count successful exports. See the [inventory guide](../examples/inventory-guide.md).

Before you choose a rule, compare these details.

1. Identify which records to count. Include rules for retries and exclusions.
2. If a current rule exists, compare both results for the same records.
3. Decide whether you can still compare the result with earlier periods.

In the [repair example](EXAMPLE.md), 6 event records represent 5 button presses. The service saved 2 new requests that day. For staffing, count the saved requests to measure incoming work.

**Match** means the result agrees with the rule for the records in the test. **Difference** means the results disagree. **Unverified** means you need more evidence.

## Answer a decision

Use the decision number, rule version, and pages from your proposal. In the [repair example](EXAMPLE.md#pending-decision-d-01), W1 counts events and W2 counts saved requests.

| Choice | Example reply | Effect |
| --- | --- | --- |
| **Keep** | For D-01, keep W1 on the website and W2 in the app. | Keep both current rules. |
| **Approve** | For D-01, approve W2, version 1, for both staffing reports. | Use the same rule for both reports in the plan. |
| **Revise** | Revise D-01 to group requests by draft date. Show both results. | See the new result before you decide. |
| **Defer** | Defer D-01 until we have the missing records. | Return to the decision later. |
| **Reject** | Reject the proposed change in D-01. | Leave the proposed change out of the plan. |

You can keep a label if its formula is unknown. The formula remains unapproved. Asking to see another calculation leaves an approved rule in effect.

To continue, say **Add the approved KPI to Orders in my local app. Run the phase 4 checks.** To stop, say **Save my approved plan**.

In phase 5, name the version and test environment you authorize.

## Create an editable dashboard

In phase 6, the assistant asks whether you want a sample dashboard based on the phase 1 findings. Choose **Build now** or **Finish**. If you already asked for a local sample, it uses that choice.

You can also request a draft directly from a saved plan or list. The assistant can build the sample without changing your app.

> Create an editable dashboard from my KPIs. Use suggested settings.

**Use suggested settings** lets the assistant choose a name, measures, and a display from the findings. It confirms who may see private totals. To choose settings yourself, leave that sentence out of your request.

Choose **Numbers**, **Charts**, or **Both**. A chart needs 2 to 12 comparable periods.

If you choose the phase 6 sample, you receive 2 private files.

| File | How to use it |
| --- | --- |
| `KPI-dashboard.html` | Open the dashboard offline in your browser. [Edit and save a copy](DASHBOARD.md#edit-and-save-a-copy). |
| `IMPLEMENTATION.md` | Find each KPI's source, checks, and next action, even for an offline copy. See the [implementation guide](IMPLEMENTATION.md). |

The offline copy shows the results available when the assistant built it. To plan live updates, name the environment you want to use. You authorize connections and release separately.

To try **Numbers**, **Charts**, and **Both**, open the [store or service example](CHART-EXAMPLES.md#change-what-you-see).

## Stop and resume

Say **stop** or **quit** to pause any review. The assistant records the mode, step, version, scope, and next task.

Keep the review files together in your private folder. If you cannot save files, ask the assistant to record only permitted findings and the next step in chat.

To continue in a new chat, provide the private review folder or the saved status from the conversation. For earlier versions, see [how the phase numbers changed](HELP.md#my-saved-instructions-use-the-earlier-phase-numbers).

> Resume this review from the saved status. Compare the current evidence with the saved version. Continue with the next unfinished task in the same mode.
