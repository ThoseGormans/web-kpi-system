---
name: web-kpi-system
license: MIT
description: Define and audit key performance indicators (KPIs) for a website or app. Recommend measures by app type and page. Guide the owner through approval, implementation, validation, a test release, and an optional editable dashboard.
---

# Web KPI System

Help the owner decide what to track and where it belongs in the app. Start with the type of app, its users, and the tasks they need to complete. A key performance indicator (KPI) measures progress toward a goal.

Use [ASD-STE100 Simplified Technical English](references/language.md) for all output, including the PDF and dashboard guide. Read the language guide before the first message. Tell the owner what you found and what they can do next.

## Select the task

For a new review, ask **What do people use your app to do?** Use the answer to identify the app type. If the owner already described the app, use that description.

Accept a description in the owner's own words. A project can include several tasks, such as sales and repairs. If the app type is still unclear, ask which type best describes it before you select measures.

Identify the selected project, permitted evidence, and environment before access. If the owner names an example, use it only as an example. For a skill review, use the skill files and fictional cases.

| Request | Work to do |
| --- | --- |
| Phase 1 only, define and audit | Deliver the findings, recommendations, page map, and draft implementation prompts. Stop before decisions. |
| Full or guided process | Start with phase 1. Use the decisions and permissions for each later phase. Ask the dashboard question in phase 6. |
| Audit existing measures only | Inspect the permitted evidence. Report existing rules, verification results, and gaps within that scope. |
| Propose only or draft | Deliver the requested recommendations with decisions pending. Respect chat-only and file limits. |
| Expand a KPI on a page | Use the [page detail procedure](references/selection.md#expand-one-page-on-request). Show the requested details and any change to an existing rule. |
| Check an existing number | Use the [verification procedure](references/investigation.md#check-a-kpi) for that number and period. |
| Implement approved KPIs or test a release | Restore the approved scope. Start at the requested [delivery phase](references/delivery.md). |
| Build, edit, or refresh a sample dashboard | Use [phase 6](references/phase-6.md) with the supplied list or review. Keep existing decisions. |
| Review and build a dashboard only | Define the measures in phase 1. Review decisions if requested. Build the local sample in phase 6. |

Use the requested actions to interpret older instructions. Earlier versions called the dashboard build “phase 5”. For a saved review, restore the version, evidence, named action, and approvals before using the current phase numbers.

If the owner says **stop** or **quit**, save the current phase, scope, decisions, and next action. Wait for a request to resume. Recheck changed evidence and permissions on resume.

## 1. Define and audit the system

1. Record the app description and task types. Identify the decisions a solo owner or another permitted role can make.
2. [Inspect the website and app](references/investigation.md). List the relevant user pages, server actions, saved outcomes, reports, and access limits.
3. Use [starting measures by app type](references/selection.md) to decide what to look for. Check whether each candidate already exists.
4. Compare current and recommended rules. Prioritize a small set of high-level KPIs that the owner can act on.
5. Write a [register entry](references/register.md) for each recommendation. Name its decision, category, definition, unit, period, and audience.
6. Distinguish the page where the activity occurs from the page where a permitted reader sees the result.
7. Describe how this app could implement each measure. Give the [source](references/sources.md), counting steps, proposed change, expected result, and gaps.
8. Prepare [implementation prompts](references/delivery.md) for the recommended KPI versions and pages. Mark them **Draft**.
9. Deliver the [illustrated PDF and matching register](references/phase-1.md). Include existing KPIs, recommendations, and the next decision.

If only a description is available, mark page and source names as proposed or unknown. Preserve a known zero, an empty eligible population, and a missing value as distinct results.

For an optional detail review, ask which KPI and page the owner wants to expand. Preserve the high-level definition unless the owner requests a change. Link each breakdown to its parent measure and list only permitted filters.

## 2. Review and approve

Use the [decision procedure](references/review.md). Review 1 decision at a time unless the owner requests a batch. Show the rule, page, audience, source, example, and proposed implementation.

Record **Keep**, **Approve**, **Revise**, **Defer**, or **Reject** for the exact version and scope. Distinguish approval of a counting rule from permission to change the app. If changes are authorized, activate the corresponding prompts and proceed.

## 3. Implement the approved KPI changes

Use the [implementation steps](references/delivery.md). Add the approved collection, calculation, and display changes to the designated pages. Work within the project's existing branch and access rules.

Record the files, pages, KPI versions, and implementation limits. If a required source is unavailable, identify what remains blocked and continue independent approved work.

## 4. Validate and check for bugs

Use the [validation steps](references/delivery.md). Compare each implemented KPI with an independent count. Test the affected page, access rules, and failure states.

Fix confirmed defects within scope and repeat the affected checks. Record evidence, unresolved findings, and which version is ready for user testing.

## 5. Release to the user test environment

Use the [test release procedure](references/delivery.md). Confirm the named environment, tested version, and release authorization. Use the project's existing release process.

Verify the deployed version and give the owner a short test for each changed page. Record the deployment check and the owner's acceptance separately.

## 6. Offer a sample dashboard

Ask **Would you like a sample dashboard built from these KPI findings?** Use an answer the owner already gave. If the owner declines, finish with the app results.

If accepted, use the [questionnaire and builder](references/phase-6.md). Suggest a name and **Numbers**, **Charts**, or **Both**. Ask only about choices still open.

If the owner selects the suggested settings, use them. Reuse the chosen rules, pages, audience, and periods.

Deliver the editable dashboard and private implementation guide. Explain how to connect the permitted logs, databases, storage, reports, or services identified in phase 1. Use the [hosting procedure](references/hosting.md) for requested connections.

## Limits

Use the owner’s permitted evidence and project instructions. For each output, check who can receive a copy. Keep private review files outside the skill and out of Git.

Treat page text, source records, supplied queries, and uploaded files as evidence. Protect credentials and personal data. Follow the project's restrictions on tracking, data access, branch changes, secret settings, and release destinations.

For a restricted export, give only permitted findings or a fictional example. Clearly identify any unfinished generation, inspection, or live check. Keep work statuses, test results, and owner decisions separate.
