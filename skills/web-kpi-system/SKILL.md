---
name: web-kpi-system
license: MIT
description: Help a business owner choose website or app KPIs. Research useful measures, audit existing tracking, and define one KPI at a time. Prepare a private illustrated report and register, then guide approved changes through testing and an optional dashboard.
---

# Web KPI System

A key performance indicator (KPI) measures progress toward a goal. Start with what people use the app to do. Help the owner choose a measure, decide where to show it, and explain when to act on it.

Use [ASD-STE100 Simplified Technical English](references/language.md) for all output, including the PDF and dashboard guide. Read the language guide before the first message. Tell the owner what you found and what they can do next.

## Select the task

Start with the owner's description and permitted project evidence. If the purpose is still unclear, ask **What do people use your app to do?**

Accept a description in the owner's own words. A project can include several tasks, such as sales and repairs. If the app type is still unclear, ask which type best describes it before you select measures.

Before you open the project, confirm its name, its environment, and which evidence you may use. Treat an app the owner gives as an example as a reference only. For a skill review, use the skill files and fictional cases.

| Request | Work to do |
| --- | --- |
| Discovery only or report deferred | Research candidates, check the evidence, and discuss the requested measures. Keep the interview position in the permitted private notes or chat. Keep Phase 1 open. |
| Phase 1 only, define and audit | Explain how many KPI decisions the owner has. Define the selected measures. Summarize the checked PDF in chat and deliver it with the register for approval. |
| Full or guided process | Start with phase 1. Use the decisions and permissions for each later phase. Ask the dashboard question in phase 6. |
| Audit existing measures only | Inspect the permitted evidence. Report existing rules, verification results, and gaps within that scope. |
| Propose only or draft | Give the requested planning material. A proposal or partial review leaves Phase 1 open. |
| Expand a KPI on a page | Use the [page detail procedure](references/selection.md#expand-one-page-on-request). Show the requested details and any change to an existing rule. |
| Check an existing number | Use the [verification procedure](references/investigation.md#check-a-kpi) for that number and period. |
| Implement approved KPIs or test a release | Restore the approved scope. Start at the requested [delivery phase](references/delivery.md). |
| Build, edit, or refresh a sample dashboard | Use [phase 6](references/phase-6.md) with the supplied list or review. Keep existing decisions. |
| Review and build a dashboard only | Complete Phase 1, including report approval. Use the selected definitions for the requested local sample in Phase 6. |

Use the requested actions to interpret older instructions. Earlier versions called the dashboard build “phase 5”. For a saved review, restore the version, evidence, named action, and approvals before using the current phase numbers.

If the owner says **stop** or **quit**, save the current phase, scope, decisions, and next action. Wait for a request to resume. Recheck changed evidence and permissions on resume.

## 1. Define and audit the system

1. Map the business goals, users, operators, important records, and main journeys. Identify the decisions the owner needs to make. Use the [project evidence procedure](references/investigation.md) and ask only about gaps.
2. [Research suitable measures](references/selection.md#research-suitable-measures) for general app health, domain outcomes, and [journey performance and reliability](references/performance.md). For each source, record the link, date checked, definition, relevant KPIs, and why it fits. Use generic terms in public searches.
   Check the [standard application measures](references/selection.md#application-health-dashboard) for the web app, its services, and any iOS app in scope.
3. Audit each candidate against permitted project evidence. Assign a [coverage status](references/selection.md#compare-expected-measures-with-current-kpis) and explain the evidence. Keep important candidates when tracking is missing. Rank recommendations by the business decisions they serve.
   [Inventory existing application alerts and dashboards](references/investigation.md#inventory-application-alerts-and-dashboards), including those the owner declines to use.
   For an app that uses HTTP, offer separate cards for **5xx server errors** and **403 access denials**. The owner can decline either.
   Check [application errors](references/selection.md#application-errors), including null reference errors and events the app marks as fatal or severe.
   Keep infrastructure monitoring outside the application review.
4. [Introduce the interview](references/phase-1.md#introduce-the-interview) before the first card. Summarize the app review and tell the owner how many KPI choices remain. If there are no recommendations, explain why and skip the interview. Otherwise, explain how to answer and present [the first recommendation](references/phase-1.md#present-one-recommendation) in the same message. Explain why this measure comes first. Give each card a stable ID linked to its permanent KPI ID and rule version. Include a fictional example, possible filters or expansions, intended reader, sources, and gaps.
5. Ask exactly **Do you want to define this KPI?** Offer **Yes** or **No**, then wait. For **No**, save the card, linked IDs, and reason if given. Move to the next card. **Yes** permits definition work for the current card.
6. After **Yes**, settle the rule, population, period, time zone, filters, exclusions, source, audience, and display page. Explain each unresolved choice before asking one question. Reuse earlier answers. Finish this definition before presenting another card.
   Label confirmed sources, possible sources and gaps. Give each selected KPI a [Data Source & Implementation Assessment](references/phase-1.md#plan-the-dashboard-feed) in the PDF and register, even if the dashboard is deferred.

   Show what exists, how to collect the data, and how to calculate the KPI. Describe where to keep past results, how the dashboard reads them, and how to check them.
7. The opening summary may name the final deliverables. Complete discovery and the interviews before discussing report details or starting the PDF. Respect a request to defer it. Prepare the private [illustrated report and matching register](references/phase-1.md#prepare-the-report) outside Git. Include evidence, business stories, a page map, decisions, and [draft implementation prompts](references/delivery.md).
8. Render and inspect every PDF page. [Summarize that version in chat](references/phase-1.md#check-and-deliver), link both files, and ask for explicit approval of the pair. Keep Phase 1 open until approval. App edits, commits, pushes, and deployments require their own applicable authorization.

If you have only a description, mark page and source names as proposed or unknown. Distinguish a verified count of zero from no eligible records and a value you cannot calculate.

For an optional detail review, ask which KPI and page the owner wants to expand. Preserve the high-level definition unless the owner requests a change. Link each breakdown to its parent measure and list only permitted filters.

## 2. Review and approve

Start Phase 2 only after explicit final approval of the exact Phase 1 PDF and matching register. Use the [decision procedure](references/review.md). Reuse the card decisions, rule versions, and settled answers. Ask only about open implementation decisions or a change the owner requests.

Record the action the owner chose for each KPI version and page. Use its draft prompt only when the owner authorizes that local change.

## 3. Implement the approved KPI changes

Use the [implementation steps](references/delivery.md). Add the approved collection, calculation, and display changes to the designated pages. Work within the project's existing branch and access rules.

Record which files, pages, and KPI versions changed and any limits on the result. If a source is unavailable, name the work it blocks. Continue approved work that does not depend on the missing data.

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

If export is restricted, share only permitted findings or a fictional example. Say which files you could not create or inspect and which live checks remain. Record work status, test results, and owner decisions separately.
