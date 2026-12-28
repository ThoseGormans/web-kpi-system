# Owner’s guide

[Overview](../README.md) · [Installation](INSTALL.md) · [Worked example](EXAMPLE.md) · [Dashboard guide](DASHBOARD.md)

Describe one thing people use your app to do, such as placing an order.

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

If the app's purpose is unclear from your description and project evidence, the assistant asks this question.

> What do people use your app to do?

You can answer in 1 sentence. For example, “I run a store that sells books online and takes paid orders for collection.”

The assistant uses your description and the evidence you permit to identify the users, operators, and records of completed tasks. It asks about details it still needs.

It checks official guidance for general app health and your app's purpose. For inventory setup, it checks whether the records show how many new households saved their first item. For a slow inventory screen, it checks whether you can measure the time until the first item becomes usable.

### Choose a set

For a class booking app, you might see this suggestion.

> **Essential** includes confirmed bookings, members who booked and cancellations.
> **Recommended** adds successful sign-ins, accounts signing in, server errors and access denials.
> **Custom** lets you change the list.

You can answer **Essential** or **Add successful sign-ins to Essential**. The assistant checks shared settings once. It explains any gaps before you approve the findings. You can ask to review individual measures instead.

After approval, the assistant shows which numbers can come from your current database, logs or files. You decide whether to save more history. A weekly count of different members needs a way to recognize the same account across days. Daily totals alone cannot give you that count.

You can keep many measures and show only your priorities. For example, ask **Show bookings and cancellations first. Keep sign-ins for a separate report.** See the [studio example](STUDIO.md).

### Review your web and iOS dashboards

> Review my website, app services, and iOS app in Phase 1. List the existing app dashboards and alerts you can verify. Record any gaps. Offer one KPI at a time. Keep infrastructure outside this review.

The assistant checks the application dashboards, panels, reports, and alerts within the scope you allow. On each dashboard, it checks what the numbers mean, who can see them, and which dates they cover. It looks for filters, trends, and the last update.

An app can alert a customer about a recall or tell an operator that bookings have failed. For each alert, the assistant looks for the rule, the time window, and who receives it. If a source is unavailable, the report names the gap.

| App question | Measures to consider |
| --- | --- |
| Can people use the app? | Successful sign-ins, distinct accounts signing in, and returning accounts. |
| Can people finish their main task? | Completions, failures, and the time until the page or screen is ready. |
| Does the app refuse a request or return a server error? | Count 403 access denials and 5xx server errors separately. |
| Did the iOS experience change after a release? | Check version adoption, crashes, hangs, launch time, and completed tasks by app version where records permit. |

Suppose 4 requests receive final replies of 200, 403, 500, and 503. That gives **1 access denial** and **2 server errors**. The 503 counts once within those 2 errors.

A 403 can mean the app correctly refused access. A timeout can leave a request without a response code. The assistant checks what happened before suggesting an action.

### Check serious application errors

A null-reference error occurs when code tries to use an object that is missing. On iOS, check for confirmed failures when code expected a value and found `nil`. An empty optional value is normal in many apps.

The assistant checks what labels such as `FATAL` and `SEVERE` mean in your app's log. It can suggest tracking how often an error occurs or which tasks it interrupts. A crash count needs evidence that the app or service process stopped unexpectedly.

For example, a service logs the same null-reference error twice during checkout. Its crash report confirms that the process stopped during the request that returned HTTP 500. One failure appears in the error, crash, and HTTP counts.

In individual review, each measure has its own Yes or No choice. Declining a KPI keeps its existing alert or dashboard in the inventory. You decide which measures to define for your dashboard.

## Read your phase 1 findings

If you choose individual review, before the first card, the assistant explains Phase 1 and tells you how many KPIs need a decision. This count covers Yes or No decisions. A Yes can lead to several questions about how to measure that KPI.

In this fictional example, a bookstore owner asked to review carts only. The assistant starts the interview in chat.

> **Phase 1 · Choose what to measure**
>
> Your store lists open carts. In this review, you’ll choose which measures can help you spot carts that need attention.
>
> **You have 2 KPI decisions to make.** Please answer Yes or No on each card. For each Yes, we’ll define that measure one question at a time.
>
> After the cards, you’ll review the findings and approve them or ask for a correction.

> **dc01 · Idle carts**
>
> **Coverage:** Data missing. The cart list shows open carts. It lacks a reliable time for the last shopper change.
>
> **Why this comes first** · Counting carts that sit unchanged can help you decide when to investigate checkout.
>
> **What counts** · Open carts where the shopper has made no change for a chosen period.
>
> **Fictional example:** Two carts have been idle for 5 and 30 hours. With a 24-hour limit, 1 qualifies.
>
> **Audience:** Store owner. **Possible filter:** Checkout stage, if recorded. **Optional detail:** Group carts by hours since the last change.
>
> Do you want to define this KPI?
>
> **Yes** or **No**

Choose **No** to record the exclusion and see the next suggestion. Choose **Yes** to define the measure.

The assistant explains each setting before you choose it. For idle carts, a 24-hour limit gives shoppers a full day to return. You decide whether that limit fits your store.

Decide what counts and which records can prove it, one question at a time. Choose the period, time zone, exclusions, audience, and display page. The assistant keeps earlier answers and confirms when they apply.

Finish this definition before moving to the next card. The card keeps its number if you pause or revise the rule.

When you finish the cards and any definitions, the assistant checks every PDF page against the matching register. It links both files and summarizes that report version in chat. Here is the closing message for the same fictional bookstore.

> **Phase 1 findings · Report version 3**
>
> You selected 1 KPI, **Idle carts**, and declined 1, **Cart age**. You chose 24 hours since the last shopper change as your idle limit.
>
> The cart list shows which carts are open. Your idle cart count is **Unknown** because the app lacks a reliable time for the last shopper change. The proposed next step is to record that time.
>
> Do you approve Phase 1 report version 3 and its matching KPI register?

Open `KPI-FINDINGS.pdf` to see the evidence. Look up the card number in `KPI-REGISTER.md` for the source fields, calculation, and draft change. Declined cards have their own list.

Each selected KPI starts with **KPI details**. Directly below, its **Data Source & Implementation Assessment** shows how the measure works today and what to change. Further details stay with that KPI.

An order can leave several log messages. The shop counts the saved order once in SQL Server. For processed files, it checks the record that confirms each file finished processing.

Both counts can appear on one dashboard. Each keeps its own source, update time, and coverage. [See the four-source example](../examples/multi-source-findings.pdf)

Approve the exact version or request a correction. For example, say **I approve Phase 1 report version 3** if both files show version 3.

A correction produces a new version for approval. Phase 1 stays open until you approve. App edits, commits, pushes, and deployment each need separate permission.

Start with the high-level results. For example, a store might need these measures.

| Measure | Suggested definition | Page and implementation idea |
| --- | --- | --- |
| Paid orders | Count each order once if its payment settled during the selected week. | On the owner’s Orders page, use the order number to link each payment to its order. |
| Time since a cart changed | For each open cart, count the hours from the last customer change to the report time. | On the owner’s Carts page, group carts by idle time. Exclude ordered, cancelled, and expired carts. |
| Active and inactive customers | Count each eligible account once. An active account had at least 1 qualifying action during the period. An inactive account had none. | Show both counts on the owner’s Customers page. Use activity records that cover the full period. |

The assistant uses the page names and access rules from your app. It marks new pages or fields as proposed changes.

For a focused review, ask **Expand cart inactivity on my Carts page. Compare idle time by item count and checkout state.** You choose which detailed measures to add under the original KPI.

For each page, the assistant writes a prompt with the steps to add the KPI. Find it in the register or in `KPI-IMPLEMENTATION-PROMPTS.md`. Review it before you approve a change.

### How will the dashboard keep its history?

Use each selected KPI's feed plan to check its history and update schedule.

- **How does it work today?** Which records prove the result, and how far back can you check them?
- **How should it work?** Which records should the dashboard read, how often, and what needs to change?
- **How will you keep it working?** Who checks for a missed update, how can they repair it, and which dates will stay unknown?

Suppose you want 365 days of service error rates, but the logs cover only 30 complete days. The report identifies the gap and explains whether you can recover older dates.

The report might recommend keeping daily counts for a year. You decide whether to authorize any change to logging or storage. [Fictional error report and feed plan](../examples/http-503-findings.pdf) · [Matching register](../examples/http-503-register.md)

See the [booking report in the earlier format](../examples/booking-findings.pdf) or [help with incomplete reports](HELP.md#where-are-my-phase-1-findings).

## From a feature to your first KPI

Suppose you built an online store and pack the orders yourself. Your question is **How many paid orders still need to ship?**

| Phase | What you and the assistant do |
| --- | --- |
| 1. Define and audit | Select **Paid orders awaiting shipment**. Decide whether partial shipments count. Define the period, owner, and Orders page. Review and approve the report version. |
| 2. Review and approve | Use that definition to decide whether to add the count to Orders. Give separate permission for local edits when ready. |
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
| Get the findings only | Use local code to recommend high-level KPIs one at a time. Stop after I review and approve the Phase 1 report. |
| Learn how the skill works | Explain the skill with a fictional example. Use the example only. |
| Review existing reports | Audit the reports in this local project. Stop after the findings. |
| Review code only | Trace the daily count through this project’s code. Use code only. |
| Get ideas first | Research measures that fit the app. Use my notes for project facts. Explain your first recommendation. Leave the PDF for later. |
| Test 1 approved rule | Compare the approved daily request count with the attached fictional records. |

If you already have a KPI list, go to [Create an editable dashboard](#create-an-editable-dashboard). For a local plan or draft, say which phases you want. The assistant records pending decisions and skips unrequested changes.

## Choose how to inspect the application

You can share local code, screenshots, or notes. If you want the assistant to inspect a signed-in page, name the test session it can use.

> Audit the local test app in this project. Compare the manager’s dashboard with the code for the same version. Use only the authorized test session.

If you must sign in, use the project’s secure browser procedure. Keep passwords, codes, and session data out of chat. Remove personal information from images and files.

An existing session or a simulated sign-in cannot verify a new sign-in with the real provider. If access is unavailable, the assistant continues with the permitted evidence.

## Read the proposal

In Phase 2, use a KPI from the approved report. Compare what the page shows today with what it would show after the change.

Look up the KPI in the register to find the database, file, log, or report that supplies it. The assistant names the source when it can identify it.

In the inventory example, the records show 3 active items. To count successful exports, you still need evidence that the exported file opens. See the [inventory guide](../examples/inventory-guide.md).

To check the effect of a change, use the approved definition.

1. Read which records count, including the rules for retries and exclusions.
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
| **Revise** | Revise D-01 to group requests by draft date. Show both results. | Review the changed definition in a new Phase 1 report version. |
| **Defer** | Defer D-01 until we have the missing records. | Return to the decision later. |
| **Reject** | Reject the proposed change in D-01. | Leave the proposed change out of the plan. |

You can keep a label if its formula is unknown. The formula remains unapproved. Asking to see another calculation leaves an approved rule in effect.

To continue, say **Add the approved KPI to Orders in my local app. Run the phase 4 checks.** To stop, say **Save my approved plan**.

In phase 5, name the version and test environment you authorize.

## Create an editable dashboard

In phase 6, the assistant asks whether you want a sample dashboard based on the phase 1 findings. Choose **Build now** or **Finish**. If you already asked for a local sample, it uses that choice.

You can also request a draft directly from a saved plan or list. The assistant can build the sample without changing your app.

> Create an editable dashboard from my KPIs. Use suggested settings.

The assistant suggests a name from the findings and confirms who may see private totals. **Use suggested settings** accepts the display choices for the measures you selected. To choose the display yourself, leave that sentence out of your request.

Choose **Numbers**, **Charts**, or **Both**. A chart needs 2 to 12 comparable periods.

If you choose the phase 6 sample, you receive 2 private files.

| File | How to use it |
| --- | --- |
| `KPI-dashboard.html` | Open the dashboard offline in your browser. [Edit and save a copy](DASHBOARD.md#edit-and-save-a-copy). |
| `IMPLEMENTATION.md` | Find each KPI's source, checks, and next action, even for an offline copy. See the [implementation guide](IMPLEMENTATION.md). |

The offline copy shows the results available when the assistant built it. To plan live updates, name the environment you want to use. You authorize connections and release separately.

To try **Numbers**, **Charts**, and **Both**, open the [store or service example](CHART-EXAMPLES.md#change-what-you-see).

## Stop and resume

Say **pause**, **stop**, or **quit** to pause a review. The assistant saves your choices, known gaps, and next task.

Keep the review files together in your private folder. If you cannot save files, ask the assistant to record only permitted findings and the next step in chat.

To continue in a new chat, provide the private review folder or the saved status from the conversation. For earlier versions, see [how the phase numbers changed](HELP.md#my-saved-instructions-use-the-earlier-phase-numbers).

> Resume this review from the saved status. Compare the current evidence with the saved version. Continue with the next unfinished task in the same mode.
