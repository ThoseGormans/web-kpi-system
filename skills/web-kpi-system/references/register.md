# KPI register

The register is the list of existing and proposed key performance indicators (KPIs). Keep 1 entry for each distinct definition. Give each entry a permanent identifier (ID).

Copy only evidence that the readers may receive. Mark restricted details as omitted. A fictional example cannot establish the current rule.

Record the app description, type, audience, and scope at the top. In Phase 1, show the existing measures and a short list of high-level recommendations. Include useful recommendations even when required data is missing.

## Group the register by goal

Use the project's categories when available. For proposed KPIs, use the [selection procedure](selection.md). Add a category when the goal requires it.

Give each KPI 1 primary category. Keep the category separate from the client, layer, and user role.

For each decision, identify the measure of the outcome. A supporting measure helps explain the outcome. A safeguard measures possible harm when the outcome improves.

If you can measure only an indirect sign of success, name the sign. Explain when it can give the wrong impression. For example, leaving a help page does not prove that the user solved the problem.

## Record each definition

Start each category with a short table. Use the following columns.

| ID and version | Current or proposed name | Decision and role | Where the result appears | Verification | Owner decision |
| --- | --- | --- | --- | --- | --- |

Below the table, give each entry the applicable details. Use **Unknown** for missing evidence. Use **None** only when evidence confirms absence.

| Field | What to record |
| --- | --- |
| Purpose | Goal, person responsible, dashboard audience, action, and limits on interpretation |
| Origin | Task type, existing or proposed definition, related IDs, exact current labels, and source references |
| Counting rule | Plain description, exact formula or query reference, unit, and entity counted |
| Population | Eligible records, filters, exclusions, access scope, and client or role differences |
| Calculation | Source fields, keys for links and duplicates, treatment of retries, rounding, and missing values |
| Time | Event or record timestamp, start and end boundaries, time zone, update frequency, and delay |
| Comparison | Reference period, preferred direction if known, and impact of definition changes on past results |
| Target | Value, source, decision date, and applicable period, or “No approved target” if the owner confirms there is none |
| Evidence | Evidence IDs for collection, calculation, and display by layer |
| Source | [Source status and instructions](sources.md) for this rule, scope, and audience. Include the read method, update time, test, and next check. |
| Decision | Link to the decision ID and rule version |

## Describe each recommendation

Use 1 entry per KPI. Start with what it counts, where the owner will see it, and what the owner can do. Give the source, calculation, and tests below that explanation.

| Include | What to write |
| --- | --- |
| Name and purpose | Identifier, rule version, category, name, decision, role, and suggested priority. |
| Definition | Unit, entity, population, calculation, time window, exclusions, duplicate rule, and treatment of missing records. |
| Existing coverage | Current result and current definition when known. State whether the measure exists, differs, can be calculated, or needs data. |
| Pages | Page or operation that records the outcome. Name the page that should display the result and who may see it. |
| Implementation | Existing records and fields, or proposed additions. Explain what to collect, where to calculate the result, and what to display. |
| Verification | Local test inputs, expected result, independent source check, and an access or missing-data case. |
| Next action | What the owner can do with the result. Identify the open decision or missing fact. |

Link each source and page to evidence. Mark a suggested page, route, field, or operation as **Proposed** when its existence is unconfirmed.

Write the draft app-change prompt for this entry in the register or in `KPI-IMPLEMENTATION-PROMPTS.md`. Include the identifier, page, rule, source, change steps, and acceptance test. Use the [delivery procedure](delivery.md) after review.

If the owner requests a [page expansion](selection.md#expand-one-page-on-request), retain the high-level definition. Link detail measures to that definition by identifier and version.

For a percentage, define the numerator and denominator.

For a time limit, identify when the observation period starts for each record. Include only records with a complete observation period in a final result. Show incomplete groups separately.

For a duration, define both endpoints, the clock, and the treatment of incomplete tasks. For a count, identify the key that makes each unit distinct.

Keep alternate labels with the same definition. If the rules differ, keep separate entries. Link them and show the difference.

Preserve the old version when a definition changes.

Use the same ID and version in an [editable dashboard](dashboard.md). Keep display labels, notes, and manual values separate from the register.

## Keep the checks separate

| Check | Evidence to record |
| --- | --- |
| Definition | Written rule or rule inferred from code |
| Collection | Available records, received events, or code that could send an event |
| Implementation | Calculation in the code or report and evidence that it ran |
| Display | Observed dashboard value and location, or evidence of a configured display only |
| Verification | Observed and expected results, arithmetic check, meaning check, period, and limits |
| Approval | Owner decision on the specified version and scope |
| Connection | Planned access, any authorized operation, and evidence of a successful read by the intended server identity |

A proposal can use data that already exists. A working calculation can have no approved definition. Approval alone does not verify the value.
