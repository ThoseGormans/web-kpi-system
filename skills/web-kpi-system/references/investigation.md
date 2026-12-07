# Investigation and verification

## Establish the scope

Start with the owner's description and the evidence you may read. Ask what people use the app to do only if the purpose remains unclear.

Read the project instructions, approved definitions, and available reports. Identify the environment, source version, clients, user roles, and tasks.

Map the people who use the app and the people who operate it. List the units the app can count. For example, one person may use several accounts. Several accounts may share one household and its properties. Check the keys and access scope before joining records.

For each main journey, trace the first action to the intended result. Find evidence that the user could use the result or that the service saved it. Include journeys that have no dashboard tile.

Compare current tracking with [measures from research](selection.md) and [user experience measures](performance.md).

Prefer permitted local evidence and fictional test data. Phase 1 can identify missing measurements without changing the app. Obtain applicable authorization before installing tools, changing instrumentation, or starting hosted tests. If an action could affect real records, examine the evidence without submitting it.

For a full review, compare routes in the source code with navigation in the running application. Include dialogs, alternate paths, and role restrictions that affect a task.

For a limited review, name the screens, roles, or sources you could check. Identify anything outside that sample.

## Select the evidence

Use the permitted sources. A review can use the graphical user interface (GUI), source code, supplied material, or a combination. Sign-in is optional.

| Source | What it can show | What still needs a separate check |
| --- | --- | --- |
| GUI | Visible labels, filters, actions, and results for the current role | Hidden rules and saved records |
| Source code | Rules, data sources, and access checks in a specific version | Whether the application runs that version and uses that rule |
| Supplied notes or images | What the material shows | Current behavior and the origin of any unexplained value |

## Inventory application alerts and dashboards

Find every application alert, dashboard, report, and relevant panel in the permitted sources. Check the web client, application services, and iOS client in scope. Look for saved definitions in the project and views in the tools the owner permits you to inspect.

Include operator dashboards, in-app reports, error alerts, and existing iOS analytics or diagnostics reports. Look for alerts that customers receive, such as a product recall. Record what triggered an alert and who should act on it.

Include disabled or muted rules. A rule in source code needs separate evidence that it runs in the reviewed environment. A notification, an alert delivery, and the user's response can have separate records.

For each item, record the following details when available.

- Name, type, environment, client or release, and affected task.
- Measure, source, filters, counting unit, time window, and last update.
- For an alert, its trigger, threshold, window, active state, receiving role, and expected action.
- For a dashboard, its audience and the measures each panel shows. Link repeated measures to the same rule.
- Evidence checked, exact scope, and gaps. Use a safe reference and role names.

Mark restricted or unseen items **Blocked** or **Unexamined**. Give the number examined and the number identified, when known. If no item was found, name the sources checked and the limits of the search.

Keep each existing item in the audit, even if its KPI is declined or outside the recommended set. Use only the application panels from a mixed dashboard. Omit host, cluster, database capacity, and network monitoring.

## Inspect signed-in screens when authorized

1. Confirm the selected site, environment, and permitted role.
2. Use an authorized session or the application's normal sign-in screen.
3. If the owner must sign in, follow the project's secure browser handoff procedure.
4. Confirm the active role, account scope, and selected filters without recording private identifiers.
5. Bring each relevant panel into view.
6. Check the result after loading finishes.
7. Compare each summary with its detail view under the same filters.

Record how the reviewer obtained access. Distinguish an observed provider sign-in, an existing session, a simulated sign-in, and a supplied screen. A supplied screen alone cannot prove sign-in.

Use a test provider only in an authorized test environment. A simulated sign-in cannot verify the real provider. Never request credentials in chat or copy session data.

Do not create accounts, change permissions, or bypass access controls to finish a review. When access is unavailable, continue the permitted checks. Leave unseen screens and results unverified.

## Review the code

Trace the active screen and report to the calculation, the data query, and the access check. Identify unused or older rules separately. Record the version, file, and relevant lines.

Compare labels with units and eligibility rules. Check server permissions, duplicate events, error handling, and private data in logs. Follow events to storage before you describe trends or outcomes across sessions.

Review the applicable tests. Run safe local checks when permitted. Distinguish a failed test from a confirmed error in the application.

If the screen and code versions or data scopes differ, report each result separately. If you cannot link them, leave the comparison unverified.

For each finding, report the severity, impact, evidence, and next check. A review alone does not authorize repairs.

## Follow each task in both directions

1. On each screen, identify the goal, the action, and the result that the person sees.
2. Follow the request through the permission check and the processing rule to the evidence of completion.
3. Find the data that the browser and the application send to the analytics service.
4. Check which events the service receives.
5. For each dashboard, report, or alert, trace the value through its filters, query, and source records.
6. Compare the 2 paths.
7. Identify the source that can confirm the outcome.
8. Explain any difference between the displayed label and the calculation.

The web layer includes public pages and browser actions. The application layer includes task screens, services, and stored records.

The same browser can show both layers. A client is the browser or application that sends a request. Identify the client when this distinction matters.

Use separate evidence for an action, a request, a saved result, and a displayed value. A function in the code might never run. A successful response might precede a failed background task.

A dashboard can calculate a KPI without a tracking event.

Read the saved record separately when possible. If retries affect the count, report event rows, distinct actions, distinct tasks, and confirmed results separately. A missing record alone cannot explain why a task did not finish.

## Record coverage

Use 1 row for each task, page or screen, role, and relevant state. Include reports that have no page. Identify the layer, client, evidence, related KPI, and inspection result.

Use **Examined**, **Partial**, **Blocked**, or **Unexamined**. Give the reason for each gap.

Keep every affected page when several pages use the same calculation. Identify tasks that need no separate KPI.

Give each source an evidence identifier (ID). Record the source type, version or date, and a safe location. Use a file and line, a query name, a report reference, or a sanitized screenshot.

Identify observations and inferences separately. For a screenshot, record the environment, version, browser, screen size, role, state, and test data.

Use the [source procedure](sources.md) for each existing calculation. Include the sources you cannot examine. Mark a source from an unused configuration as unconfirmed.

Report how many entries you examined out of the total you found. If the total is unknown, say so.

Use these findings to prepare the [Phase 1 interview and report](phase-1.md). In the final report, include the existing measures, completed definitions, and separate list of excluded recommendations. Link each selected KPI to its page, source, proposed change, and expected test result.

With only a public URL, report visible actions and labels. Leave hidden calculations, saved outcomes, and private dashboards unverified.

## Check a KPI

1. Identify the rule version and whether it is current, proposed, or approved.
2. Match the source records, access scope, filters, period, time zone, and update time.
3. Calculate the expected result from the source records with an independent method.
4. Compare the expected and observed values with the specified rounding rule or tolerance.
5. If the values differ, locate the first step where the difference occurs.
6. Record the result, evidence IDs, and limits.

For a percentage, show both counts. A second run of the same query cannot confirm that its counting rule is correct.

Check the arithmetic and the meaning separately. A chart can match its query and still give the wrong count for the stated goal.

| Result | When to use it |
| --- | --- |
| Match | Both values agree for the stated rule, records, and period. |
| Difference | Comparable values disagree, or the counting rule conflicts with the stated goal. Identify which check failed. |
| Unverified | Evidence is missing or the scope differs. A worked example alone cannot verify a dashboard. |

If supplied test records agree with a supplied report value, record a match for that test. Leave live behavior unverified.

Without an approved definition, you can check the current calculation. Leave the check against an approved definition unverified.

## Select relevant test cases

| Case | What to check |
| --- | --- |
| Retry, cancellation, or failure | Count attempts separately from confirmed outcomes. Check delayed success after an error. |
| Multiple clients or duplicate records | Use a shared task or record key for 1 outcome. If the link is uncertain, leave the combined count unverified. |
| Access limits | Use the same account or organization scope for both counts. Exclude records the role cannot access. |
| Time limits | Check period boundaries, time zones, late records, and incomplete observation periods. |
| Percentages and totals | Use the correct population. Calculate the total from its records. Do not average group percentages without the correct weights. |
| No data | Distinguish a confirmed zero from missing data and an empty population. Do not divide by zero. |

Use only the fields that the check requires. Keep raw keys in the authorized environment. Remove private data from screenshots, logs, paths, and examples.
