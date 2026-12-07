# Owner’s guide

[Overview](../README.md) · [Installation](INSTALL.md) · [Worked example](EXAMPLE.md) · [Dashboard guide](DASHBOARD.md)

You built your site or app on your own. How will you know if people can finish what they came to do?

**Start with the project you have.** You can use this skill without a dashboard, an analytics service, or a list of things to measure.

A key performance indicator (KPI) measures progress toward a goal. The assistant suggests a goal, a measure, and an action you can take. You choose what belongs on your first dashboard.

## Start the guided review

1. [Install the skill](INSTALL.md).
2. Open your project in Codex.
3. Send this request.

> Use $web-kpi-system for a full review and build. I built this app myself. I do not know what to measure yet.
>
> Use only the local code and any fictional test records in this project. Suggest what I should track first and why.
>
> Ask me about 1 decision at a time. Build a private offline dashboard for me. Leave my app unchanged.

If you have only a description or screen images, say **Use only the material I provide**. Remove personal data and secrets before you share anything.

## Read your phase 1 findings

Start with **Phase 1 only** if you want to learn what your app already records. Full and guided reviews also include this step, even for a draft.

Phase 1 requires 2 private files. You receive them before the assistant proposes rules, asks for approval, or builds a dashboard.

| File | What you learn |
| --- | --- |
| `KPI-FINDINGS.pdf` | An illustrated report in Portable Document Format (PDF) shows what users do, what confirms success, and what evidence is missing. |
| `KPI-REGISTER.md` | The register lists the current measures, counting rules, and sources the assistant found. |

The report can show what your app records even if you have no KPIs. Open the [fictional booking report](../examples/booking-findings.pdf) in your browser to see an example.

If export is restricted, the assistant shares only permitted findings. If it cannot create or inspect the report, it explains [what remains incomplete](HELP.md#where-are-my-phase-1-findings).

## From a feature to your first KPI

Suppose you built an online store. You also pack the orders yourself. A useful first question is **How many paid orders still need to ship?**

| Phase | What you and the assistant do |
| --- | --- |
| 1. Examine | The assistant checks how your store records payments, cancellations, and shipments. You receive the illustrated findings and the current register. |
| 2. Define | It proposes **Paid orders awaiting shipment**. Count each paid order once if it still has goods to ship. Exclude cancelled orders. |
| 3. Decide | You decide whether to include orders you shipped in part. The assistant shows how each choice affects the count. |
| 4. Verify | The assistant checks the count against the available order records. If shipment status is missing, the result is **Unknown**. |
| 5. Build | You choose a dashboard name and display. The assistant prepares the dashboard and a private guide to update the count. |

Suppose 5 fictional customers paid for 1 order each. You shipped 2 orders in full and cancelled 1. Of the remaining 2 orders, you shipped 1 in part.

If you include partial shipments, the dashboard shows **2 orders awaiting shipment**. If you exclude them, it shows **1**.

To find all the goods you still need to pack, include partial shipments. Open your store’s order list to find those 2 orders. The dashboard can show the count without customer names or addresses.

If you have no records yet, ask for a draft. Use **Unknown** for missing results. You can also request a separate example with fictional values.

## Choose a shorter review

| Your goal | Request to copy into Codex |
| --- | --- |
| Get the findings only | Use $web-kpi-system for phase 1 only. Examine the local code. Stop after the illustrated report and current register. |
| Learn how the skill works | Explain $web-kpi-system with a fictional example. Do not open an application. |
| Check existing reports | Use $web-kpi-system to audit the reports in this local project. Stop after the findings. |
| Review code only | Use $web-kpi-system to trace the daily count through this project’s code. Do not sign in. |
| Get ideas first | Use $web-kpi-system to suggest what I should measure from these notes. Stop after the proposal. |
| Check 1 approved rule | Use $web-kpi-system to verify the approved daily request count against the attached fictional records. |

If you already have a KPI list, go to [Create an editable dashboard](#create-an-editable-dashboard). Only a guided review asks for rule approval. Naming an app as an example does not authorize the assistant to open it.

## Choose how to inspect the application

Sign-in through the graphical user interface (GUI) is optional. You can use code, supplied images, or notes without signing in.

> Use $web-kpi-system to audit the local test app in this project. Compare the manager’s dashboard with the code for the same version. Use only the authorized test session.

If you must sign in, use the project’s secure browser procedure. Keep passwords, codes, and session data out of chat. Remove personal information from images and files.

An existing session or a simulated sign-in cannot verify a new sign-in with the real provider. If access is unavailable, the assistant continues with the permitted evidence.

## Read the proposal

In phase 2, the assistant adds proposed rules to the **KPI register** by category. The **dashboard plan** shows when to check each result and what you can do. You can start with 1 measure.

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

In phase 4, the assistant repeats the affected checks and shows the revised plan. You decide separately whether to approve that version and scope. Approval does not authorize new tracking, code changes, publication, or deployment.

## Create an editable dashboard

With a **full review and build**, the assistant continues to **Phase 5 · Build the dashboard** after phase 4. If you left the choice open, select **Build now** or **Finish with the plan**.

You can start phase 5 directly with a saved plan or a short list.

> Use $web-kpi-system. Create an editable dashboard from my KPIs. Use suggested settings.

**Use suggested settings** lets the assistant build a local copy from the findings. If access is unclear, it asks before including private totals. To choose the settings yourself, omit that sentence.

The assistant suggests a name, measures, and a display. It skips questions you already answered. It asks about 1 remaining choice at a time.

Choose **Numbers**, **Charts**, or **Both**. Start with **Numbers** if you have only 1 period. A chart shows results for 2 to 12 comparable periods.

Phase 5 gives you 2 private files.

| File | How to use it |
| --- | --- |
| `KPI-dashboard.html` | Open the dashboard offline in your browser. [Edit and save a copy](DASHBOARD.md#edit-and-save-a-copy). |
| `IMPLEMENTATION.md` | Find each KPI's source, checks, and next action, even for an offline copy. See the [implementation guide](IMPLEMENTATION.md). |

Building the file leaves your rule decisions unchanged. The offline file does not update automatically.

To plan live updates, tell the assistant where you want to run the dashboard. Connecting data or deploying the dashboard needs separate authorization.

To try **Numbers**, **Charts**, and **Both**, open the [store or service example](CHART-EXAMPLES.md#change-what-you-see).

## Stop and resume

Say **stop** or **quit** to pause any review. The assistant records the mode, step, version, scope, and next task.

Keep the phase 1 findings, register, `DASHBOARD-PLAN.md`, and `STATUS.md` in your private review folder. If you cannot save files, ask the assistant to record only permitted findings and the next step in chat.

To continue in a new chat, provide the private review folder or the saved status from the conversation.

> Use $web-kpi-system to resume this review from the saved status. Check whether the evidence changed. Continue with the next unfinished task in the same mode.
