# Owner’s guide

[Overview](../README.md) · [Installation](INSTALL.md) · [Worked example](EXAMPLE.md) · [Dashboard guide](DASHBOARD.md)

**Start with a decision you need to make.** A key performance indicator (KPI) measures progress toward a goal. The skill helps you check whether a dashboard value supports that decision.

If you already have a list of KPIs, you can [create an editable dashboard](#create-an-editable-dashboard) without a review.

## Start the guided review

1. Open the project you want to review in Codex.
2. Choose a task and a user role.
3. Specify which environment and records the assistant can examine.
4. To complete all 5 phases, send a request like this one.

> Use $web-kpi-system for a full review and build. I assign staff to new repair requests each morning. Use only the local code and fictional test records in this project.
>
> Show what the website and app already count. Ask me about 1 decision at a time. Build an offline dashboard with instructions to check and update each total.

Replace the repair task with your own. If you need help choosing a task, use this request.

> Use $web-kpi-system to identify what users do in this project. Use local evidence only. Suggest which results I should track first and explain why.

The assistant selects possible measures by task. A shop that also books repairs can need separate measures for orders and completed visits.

## Choose a shorter review

| Your goal | Request to copy into Codex |
| --- | --- |
| Learn how the skill works | Explain $web-kpi-system with a fictional example. Do not open an application. |
| Check existing reports | Use $web-kpi-system to audit the reports in this local project. Stop after the findings. |
| Review code only | Use $web-kpi-system to trace the daily count through this project’s code. Do not sign in. |
| See a proposal | Use $web-kpi-system to propose a dashboard for the dispatcher from these notes. Leave the decisions open. |
| Check 1 approved rule | Use $web-kpi-system to verify the approved daily request count against the attached fictional records. |

Only a guided review asks for approval. Naming an app as an example does not authorize the assistant to open it.

## Choose how to inspect the application

Sign-in through the graphical user interface (GUI) is optional. You can use code, supplied images, or notes without signing in.

> Use $web-kpi-system to audit the local test app in this project. Compare the manager’s dashboard with the code for the same version. Use only the authorized test session.

If you must sign in, use the project’s secure browser procedure. Keep passwords, codes, and session data out of chat. Remove personal information from images and files.

An existing session or a simulated sign-in cannot verify a new sign-in with the real provider. If access is unavailable, the assistant continues with the permitted evidence.

## Read the proposal

The **KPI register** lists current and proposed rules by category. The **dashboard plan** shows who reviews each result, how often, and what action they can take.

The assistant records each KPI's source as it examines the project. It looks for evidence in databases, file storage, logs, and reports. It marks the source **Traced**, **Partial**, or **Unknown**.

The [inventory example](../examples/inventory-guide.md) shows how the assistant uses these findings. It can count 3 active items, but it cannot confirm successful exports.

Check 3 things before you choose a rule.

1. Check which records count, including retries and exclusions.
2. Compare the current and proposed results for the same source data.
3. Check whether the change affects comparisons with earlier periods.

In the [repair example](EXAMPLE.md), 6 event records represent 5 button presses. The service saved 2 new requests that day. For staffing, count the saved requests to measure incoming work.

A **Match** applies only to the evidence and rule checked. A **Difference** identifies a conflict. **Unverified** means the available evidence cannot settle the check.

## Answer a decision

Use the decision number, rule version, and scope from the proposal. These replies apply to [decision D-01](EXAMPLE.md#pending-decision-d-01) in version 1. W1 counts event rows and W2 counts saved requests.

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

The assistant skips questions you already answered. It suggests a name, measures, and a display for your role. It asks about 1 remaining choice at a time.

Choose **Numbers**, **Charts**, or **Both**. Check the order and periods for your measures. Choose a local copy or name the environment you want to prepare for.

You receive 2 private files.

| File | How to use it |
| --- | --- |
| `KPI-dashboard.html` | Open the dashboard offline in your browser. [Edit and save a copy](DASHBOARD.md#edit-and-save-a-copy). |
| `IMPLEMENTATION.md` | Find each KPI's source, checks, and next action, even for an offline copy. See the [implementation guide](IMPLEMENTATION.md). |

Building the dashboard leaves rule decisions unchanged. Deployment needs separate authorization.

To try **Numbers**, **Charts**, and **Both**, open the [store or service example](CHART-EXAMPLES.md#change-what-you-see).

## Stop and resume

Say **stop** or **quit** to pause any review. The assistant records the mode, step, version, scope, and next task.

The usual review files are `KPI-REGISTER.md`, `DASHBOARD-PLAN.md`, and `STATUS.md`. Keep them in the private review folder. If you prefer chat, say **Keep this review in the conversation**.

To continue in a new chat, provide the private review folder or the saved status from the conversation.

> Use $web-kpi-system to resume this review from the saved status. Check whether the evidence changed. Continue with the next unfinished task in the same mode.
