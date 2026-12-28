# KPI register

The private register preserves the research, audit, business decision cards, selected KPI definitions, and owner exclusions for one report version. Use the [package builder](phase-1.md#build-the-private-pdf) to generate it with the PDF from the same input.

Copy only evidence that the readers may receive. Mark restricted details as omitted. A fictional example cannot establish the current rule.

Put the report version, app description, type, audience, period, scope, and evidence references at the top. Use the same version and scope in the PDF.

## Record the Phase 1 interview

Keep the recommendation queue and unfinished answers in the private review notes. For [starter sets](starter.md), record the exact group selection against each included ID. Keep other candidates outside the set unless explicitly declined. For individual review follow the [Phase 1 interview](phase-1.md). A **Yes** starts definition of the current KPI. A **No** records an exclusion for the version offered. An unanswered card stays open.

Save the active decision card ID, its permanent KPI ID, rule version, confirmed settings, earlier notes, and next question. For chat-only reviews, leave a checkpoint in the conversation. To resume in a new chat, the owner supplies that checkpoint. Keep the same ID mapping across a pause, decline, reordering, or revision. Preserve the offered version and identify the settled version separately. If a note concerns another KPI, keep it with that KPI's ID. Reuse settled answers within their confirmed scope.

Complete the register after the owner answers the last recommendation.

| Section | What to enter |
| --- | --- |
| Journeys and page map | Give the user, operator, record type, starting action, and usable or saved outcome. Map the source and display pages to the selected rule version and draft prompt. |
| Research | Give each public source a title, link, date checked, suggested definition, affected KPI IDs, and reason it fits this business. Record any research limit. |
| Application alerts and dashboards | List each existing application alert and dashboard you could inspect. Include web, application programming interface (API), and iOS sources in scope. Record any source you could not check. |
| Candidate audit | Give each KPI's permanent ID, name, business question, qualifying outcome, coverage classification, and current rule. Record the fields, timestamps, history, access, verification, gaps, and risk of misinterpretation. For an unsuccessful search, write **not found in the sources checked** and identify them. |
| Existing tracking | Keep the observed rules and verification results. Link the selected definition if there is one. |
| Decision cards | Preserve the cards in interview order. Link each stable card ID to a permanent KPI ID and rule version, including every **No**. Keep the offered meaning, example, filters, expansions, audience, sources, and gaps with the decision. |
| Selected definitions | Include one complete entry for each KPI the owner chose to define. Group entries by category. |
| Data Source & Implementation Assessment | Include this section for every selected KPI. Match the [assessment](phase-1.md#plan-the-dashboard-feed) in the PDF by KPI ID and settled rule version. |
| Trends and breakdowns | Record the decision, comparable counts and periods, denominator, and permitted groups. Separate the observation from possible explanations. Give the next action or state what remains unknown. |
| Excluded recommendations | For each **No**, give the card ID, KPI ID and name, offered version, and reason. Use **Owner declined. Reason not given.** when needed. |
| Other important candidates | Explain why a candidate was screened out or retained only for diagnosis. Record unoffered options separately from owner decisions. |

State the selected and excluded counts, including zero. A choice to exclude an existing KPI applies to this review. Keep the observed KPI in the audit. Include draft implementation prompts for selected definitions only.

For each alert or dashboard, give its name, platform, audience, source, and current rule. Record the period, filters, and configured threshold when applicable. State who uses the result and what they can do. Identify any limit on access, coverage, or verification.

Use a **Source check** entry for an empty or restricted source. For example, “The owner shared the iOS dashboard list. Alert settings were inaccessible.” Document the evidence even when the owner declines every KPI. Include only application measures from a dashboard that also shows infrastructure.

## Group the register by goal

Use the project's categories when available. For proposed KPIs, use the [selection procedure](selection.md). Add a category when the goal requires it.

Give each KPI 1 primary category. Keep the category separate from the client, layer, and user role.

For each decision, identify the measure of the outcome. A supporting measure helps explain the outcome. A safeguard measures possible harm when the outcome improves.

If you can measure only an indirect sign of success, explain its limits. For example, a user can leave a help page with their problem still unresolved.

## Record each definition

Start each category with a short table.

| Card ID | KPI ID and version | Current or proposed name | Decision and role | Where the result appears | Verification | Owner decision |
| --- | --- | --- | --- | --- | --- | --- |

Below the table, give each entry the applicable details. Use **Unknown** for missing evidence. Use **None** only when evidence confirms absence.

| Field | What to record |
| --- | --- |
| Purpose | Goal, person responsible, dashboard audience, action, and limits on interpretation |
| Origin | Task type, existing or proposed definition, related IDs, exact current labels, and source references |
| Counting rule | Final definition in the owner's words. Give the exact reproducible calculation, unit, and counted entity in the technical entry. |
| Population | Eligible records, filters, exclusions, access scope, and client or role differences |
| Calculation | Source fields, keys for links and duplicates, treatment of retries, rounding, and missing values |
| Time | Event or record timestamp, start and end boundaries, time zone, update frequency, and delay |
| Comparison | Reference period, preferred direction if known, and impact of definition changes on past results |
| Target | Baseline, value, source, reason, decision date, and applicable period. Mark a proposed target as such. If the baseline is unknown, identify how to measure it. |
| Evidence | Evidence IDs for collection, calculation, and display by layer |
| Source | Name the final source in business terms. Keep the [technical source and checks](sources.md) with the fields, timestamp, read method, update time, and next check. |
| Example | A small input and the result under this rule. Identify fictional data. |
| Measurement gaps | Missing fields, history, access, or evidence, and the effect on the result. If no gap is known, say so. |
| Decision and earlier notes | Link the definition to the card and rule version. Record confirmed choices and their scope. Record exact-version report approval and later implementation permission separately. |

## Describe each recommendation

Use this template for each selected definition. Start with what it counts, where the owner will see it, and what the owner can do. Give the source, calculation, and tests below that explanation.

| Include | What to write |
| --- | --- |
| Name and purpose | Identifier, rule version, category, name, decision, role, and suggested priority. |
| Definition | Unit, entity, population, calculation, time window, time zone, filters, exclusions, duplicate rule, and treatment of missing records. |
| Existing coverage | Record the applicable [coverage classification](selection.md#compare-expected-measures-with-current-kpis), current rule, and result when known. |
| Pages | Page or operation that records the outcome. Name the page that should display the result and who may see it. |
| Implementation | Existing records and fields, or proposed additions. Explain what to collect, where to calculate the result, and what to display. |
| Example | A concrete input and its expected result under the selected rule. |
| Verification | Local acceptance test, independent source check, and an access or missing-data case. |
| Measurement gaps | What is unknown, why it affects the result, and which check can resolve it. |

After the owner's overview, give the current coverage, evidence and source in the **Data Source & Implementation Assessment**. Explain how to collect the outcome, what must change, and how to calculate and refresh the number.

Describe where to keep past results and how the authorized dashboard reads them. Name an independent check for the same period and population. Record what it verified and what remains open.

Link each source and page to evidence. Mark a suggested page, route, field, or operation as **Proposed**. A source can prove one part of the calculation while other parts remain **Unknown**. Keep the next check with each gap.

Keep the draft app-change prompt with this entry in the register. Include the exact report version, card and KPI identifiers, rule version, page, audience, calculation, source, change steps, and acceptance test. Link any separately requested prompt file to this entry. Use the [delivery procedure](delivery.md) after review.

If the owner requests a [page expansion](selection.md#expand-one-page-on-request), retain the high-level definition. Link detail measures to that definition by identifier and version.

For a percentage, define the numerator and denominator.

For a time limit, identify when the observation period starts for each record. Include only records with a complete observation period in a final result. Show incomplete groups separately.

For a duration, define both endpoints, the clock, and the treatment of incomplete tasks. For a count, identify the key that makes each unit distinct.

For [journey performance](performance.md), name the decision and the action to take if performance is poor. Specify both timing boundaries, eligible attempts, clock, units, period, data coverage, and allowed conditions.

Show the median, slow-end percentile, and timed sample count with the counts of failures and missing outcomes. Explain how retries, cancellations, and incomplete attempts count.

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
| Phase 1 report approval | Explicit owner reply for the exact PDF and register version presented after inspection. Keep the reply in the private status record. |
| Implementation permission | Separate decision for named changes, pages, and scope. |
| Connection | Planned access, any authorized operation, and evidence of a successful read by the intended server identity |

A proposal can use data that already exists. A working calculation can have no approved definition. Approval alone does not verify the value.

Before delivery, compare both files with the decision history and prior ID mappings. Check every card, selected definition, and decline reason against the exact version presented. Compare each business rule and example with the technical calculation, source, time zone, filters, and scope. Check the evidence, stories, illustrated page links, and implementation prompts. Correct material differences and inspect every rendered PDF page before asking for approval.
