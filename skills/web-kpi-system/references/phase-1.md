# Phase 1 · Define and audit the system

## Discover what would help the owner

1. Identify the business decision. Find out who uses the app, what they came to do, and what a successful result looks like. Use the owner's description and [permitted project evidence](investigation.md). Ask only about unresolved facts that affect a measure.
2. Map the main journeys, operators, records, and relationships. For each journey, identify the goal, starting action, and evidence of a usable result or completed task.
3. [Research suitable measures](selection.md#research-suitable-measures) for general app health, domain outcomes, and [performance and reliability](performance.md). Open authoritative sources. Record the source, public link, date checked, suggested definition, affected KPI IDs, and reason it fits this decision. Keep private project details out of searches. Record restricted or unavailable research.
4. Audit existing reports and tracking for each candidate, including journeys with no dashboard. Record how it works today. Check the current rule, fields, timestamps, access, history, and coverage. Describe what the source can prove and how someone could misread the result.
   [Inventory the existing alerts and dashboards](investigation.md#inventory-application-alerts-and-dashboards) across the application clients and services in scope.
5. Assign **Existing**, **Different rule**, **Can calculate**, **Data missing**, **Unknown**, or **Does not apply** under the [coverage rules](selection.md#compare-expected-measures-with-current-kpis). If a search finds no matching measure, write **not found in the sources checked** and name those sources. Use project evidence to establish whether the proposed rule can be calculated.
6. Give each candidate a permanent KPI ID. Recommend a small core set by business value. Identify the reader, question, decision, and action. Keep useful candidates with missing data. Explain each important omission and keep diagnostic timings with the outcome they help explain.

Use the [application health checklist](selection.md#application-health-dashboard) for standard web and iOS measures. For an HTTP application, list **5xx server errors** and **403 access denials** separately in Recommended. In individual review, offer a card for each measure. The owner can set either measure aside.

Consider which comparisons would explain growth, first useful results, continued use, task quality, or failure. Compare like periods, populations, definitions, and operating conditions. Label observations, interpretations, and evidence gaps. A trend alone cannot establish a cause.

Keep the candidate audit and interview notes private and outside Git. The opening summary may name the final deliverables. Complete discovery and the selected definitions before discussing report details, drafting the PDF, or generating it. If the owner defers report work, pause there until asked to resume.

## Introduce the interview

Use this interview and the next card prompts only for individual review. For [starter sets](starter.md), one explicit selection covers the listed rules. Apply the same evidence, definition and report checks to both paths.

After the audit, open the interview with a short summary in chat. State what people use this app to do and what you checked. Explain what the owner will decide and how the answers lead to the review of the findings.

Count each distinct KPI you plan to offer in this review, including cards you have yet to show. Use the audited offer set and its permanent KPI IDs. Exclude screened-out candidates, optional breakdowns without their own card, definition questions, and final report approval.

If the owner asks for a count before the audit is ready, explain what you still need to check.

This fictional inventory app has 3 recommendations in scope.

> **Phase 1 · Choose what to measure**
>
> Households use this app to record what they own. I checked how the app saves items and prepares reports.
>
> You have **3 KPI decisions** to make. Please answer **Yes** or **No** for each measure. If you choose Yes, we will define that measure together before moving on.
>
> After the questions, you will review the findings. Phase 1 ends when you approve them.

Use the actual count and the owner's scope. Follow the summary immediately with the first card in the same message. Ask only the card's Yes/No question. For a chat-only or deferred review, tell the owner where the requested work stops.

On resume, give the number answered, the current total, and the number still awaiting Yes or No. If the opening was missed, give the summary and current counts before the next unanswered question. A **Yes** counts as answered even while its definition is open.

Continue with the current definition's next unanswered question or the next undecided card. If the offer set changes, give the revised count and a short reason. Keep earlier answers and IDs.

If the audit found no recommendations to offer, say so and explain why. Skip the card question. For a full Phase 1 review, continue to the findings after any open definitions are complete.

## Present one recommendation

Use 1 short business decision card per recommendation. Assign its ID when first offered, for example **dc01**, **dc02**. Link it to the permanent KPI ID and the proposed rule version. Keep that mapping after a decline, pause, change of order, or report revision. Give a changed rule a new version and retain its history. Never recycle a card or KPI ID for a different measure.

On the first card, use the `meaning` field to explain why you recommend this measure first. In 1 sentence, name the owner's next decision and the outcome that would help them make it. Ask only the usual interview question.

Keep the technical audit in the register. Use ordinary business terms on the card. State each proposed filter or expansion as an option. In this fictional example, a class owner is deciding whether to review next week's schedule.

| Card detail | Example |
| --- | --- |
| Decision card and KPI | **dc01 · Weekly confirmed bookings** (B1, rule v1) |
| Current coverage | **Can calculate** for the supplied week. The owner says the list includes every booking first confirmed that week. |
| Meaning and reason | I recommend this first because this week's confirmed bookings can help you decide whether to review next week's schedule. |
| What it could track | Bookings that received their first confirmation this week. |
| Fictional example | Imagine 3 bookings. Sending 1 confirmation twice still gives 3 bookings. |
| Possible filters | Reporting week for this owner's bookings. |
| Optional expansions | Compare classes if class names and capacity records become available. |
| Who could use it | The class owner, viewing their own bookings. |
| Known sources and gaps | The list includes first confirmation dates. How the live service records them still needs a check. |

Show the coverage label on every card, including **Unknown**. Use **No useful filter identified** or **No expansion proposed** when appropriate. A possible source on a card is a place to investigate. Call it a confirmed source for a specific outcome, population and period only when permitted evidence supports that claim. A **Yes** selects the KPI for definition. The source still needs a check.

Ask exactly this question. Offer both answers.

> Do you want to define this KPI?
>
> Yes / No

Wait for the answer. For **No**, record the card ID, KPI ID, name, rule version offered, and the owner's reason if given. Otherwise record **Owner declined. Reason not given.** Move to the next card. A screened-out candidate has no owner decision. For an unclear answer, leave this card open. **Yes** permits definition work for this KPI only.

## Define the selected KPI

Ask 1 definition question at a time. Explain how the proposed setting affects the result. Give the owner a choice and wait for their answer.

For example, an automatic refresh can reset a cart's clock while the shopper is away. Explain this effect before asking which action should reset the idle time.

Settle the following choices for the current KPI.

| Setting | What to settle |
| --- | --- |
| Qualifying outcome | The event or record that proves the task met its completion or ready condition. |
| Calculation | The unit, counting steps, and treatment of retries, duplicate events, and missing evidence. For a rate, define both counts. |
| Eligible population | Which records or people can enter the calculation. |
| Period and time zone | Choose the reporting window, cutoff, event time, and time zone. Explain a boundary that could change the count. |
| Filters and expansions | Settle the useful, permitted filters for this version. Record deferred options. Give any separately selected new rule its own card and KPI ID. |
| Source and coverage | Identify the record that proves the outcome, what the data covers, and how missing evidence affects the result. Give the final source in business terms. Keep exact fields and timestamps in the technical entry. |
| Dashboard history | Explain what dates the owner can compare today. If the required history is unclear, explain a useful window and ask how far back the dashboard should go. Reuse the answer for other KPIs in its scope. |
| Audience | Who may see the result and whose records that person may see. |
| Display page | Where the permitted reader should see the result. Identify the page or service that records the activity separately. |
| Exclusions | Which otherwise eligible records to leave out and why. Record when none apply. |

Save each answer under the decision card, KPI ID, and rule version. If the owner answers a later question early, keep it as a note. When that setting comes up, state the earlier answer and its effect.

Reuse a clear choice for this KPI or for all KPIs in scope. Confirm it in the summary. For example, “Only I should see all totals” sets the audience for each measure. If the earlier note is tentative or specific to a different KPI, ask whether it applies here. Wait for that answer before asking another question. If the owner changes a setting, keep the earlier note and update the affected example.

For a geographic filter, say what the location represents. An account holder's home, a property, a service area, and a session location can differ. An approximate network location cannot establish a person's residence.

Before offering a geographic comparison, confirm the source, meaning, permitted use, and coverage. Use the least detailed permitted grouping that answers the question. Keep unknown locations visible.

Combine or withhold small or identifiable groups, including any that totals or overlapping filters reveal. Omit precise addresses, raw IP addresses, and individual coordinates from cards and reports.

For a timing or reliability measure, use the [journey measurement rules](performance.md). Explain the proposed boundaries and failure handling before each affected choice. Use the observed baseline when discussing targets. If it is missing, record the baseline check as the next action.

Read back the settled rule in business terms with a worked example, source, filters, audience, display page, and remaining gaps. Record the exact calculation separately. A definition can be complete while its current value is unknown. Resolve each required choice or record the owner's exclusion before presenting the next card. On pause, save the active card, rule version, selections, notes, open question, and queue position.

## Plan the dashboard feed

A feed supplies the numbers the dashboard reads. Give every selected KPI a **Data Source & Implementation Assessment**. Use the same evidence, rule version and scope in the PDF and register. Write **Proposed** for a suggested change. Write **Unknown** for an unverified step and give the next check. A confirmed source can still lack records for some dates or readers.

1. **Trace today's implementation.** Follow one eligible outcome from its source through storage and calculation to the display. Record the layer, effective settings, evidence date, access scope, and history you could verify. Code that can write a log proves only that the code exists. If a link is unverified, write **Unknown** and name the next check.
2. **Describe collection and calculation.** Name the record that proves the outcome and the method that reads it. For example, a scheduled job can read confirmed orders. Explain the change needed, the counting rule, and how to handle duplicates and late records. Identify the existing parts that can be reused.
3. **Plan the history.** Record the requested period, the configured retention, and the earliest date with verified complete data. Distinguish data the dashboard can query on time from an archive that needs a restore. A rolling 365 days of daily totals can be a useful proposal. Verify that the period, detail, and cost fit the decision. A previous-year comparison can require a longer window.
4. **Keep missing days visible.** State which dates can be rebuilt from permitted, complete records. A longer retention setting cannot restore expired records. If collection starts today, show earlier unsupported dates as **Unknown**. Define when the first complete period will be ready.
5. **Trace a result to its reader.** Identify where the calculated result will be kept, its scope, rule version and period. Explain how the authorized dashboard reads those results, how often they refresh, and when to show stale or missing data. If the dashboard reads directly from the source, explain how it can reproduce past results.
6. **Plan operating checks.** Detect missed days, late or duplicate events, and changes to source fields. Keep the cutoff, rule version, and last successful update with the result. Name the role that repairs the feed.

Compare one period with independent records for the same scope and rule. Record the result or the check still needed.

For an application review, name any missing service the selected KPI needs. Record its effect on the result or history. Keep infrastructure monitoring and provisioning outside this review. A separate, authorized infrastructure review can evaluate changes to that service.

The dashboard and its raw logs can have different retention periods. A private daily summary can meet the chart's needs with fewer stored details. Keep only permitted group labels and counts.

List the filters or calculations the summary cannot support. For example, one user can appear in several daily counts, so adding them cannot give a monthly distinct count. Report approval authorizes the plan only.

### Example · Does the app record HTTP 503 responses?

HTTP 503 means a service is temporarily unavailable. Use the recorded final HTTP response for the reviewed application operation. Identify whether the source observes the response at the client or the service. An app exception alone cannot establish the final status. [HTTP 503 definition](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.6.4) · [OpenTelemetry HTTP status field](https://opentelemetry.io/docs/specs/semconv/registry/attributes/http/)

A gateway can return 503 before an application service sees the request. Use gateway evidence only if you can isolate the app's traffic. State which boundary produced or observed each response. Leave the cause **Unknown** when the source cannot identify it.

Check the final status, timestamp, route scope, sampling, and coverage. Exclude unrelated traffic. Count each qualifying response once across client, service, and gateway copies.

For a 503 rate, count only final responses with status 503 in the numerator. A rate for all server errors counts final responses with status 500 through 599. Keep these rules separate. Both can use all eligible final responses from the same layer as their denominator. Count each request attempt once. Document how client retries and internal retries differ. A request with no known response is a separate outcome. A complete day with no eligible responses has no rate. [HTTP server error class](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.6)

For **403 access denials**, count final responses with status 403. Keep 401 responses and failed sign-in events outside this count. An expected refusal can enforce the correct access rule. Confirm a permission defect only with evidence of the intended access. [HTTP 403 definition](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.4)

For a 403 rate, divide the 403 count by eligible final responses for the same routes, period, and observation point.

**Fictional example.** One app returned 200, 403, 500, and 503 for 4 requests. That gives 2 server errors and 1 access denial.

The 503 is already in the server error count. A second log entry for the same reply adds nothing.

For a longer reporting period, first check that every requested day is complete. If a day is missing, show **Unknown** for the full period and identify the gap. For a complete period, add the daily counts before calculating the percentage. Test the oldest required date, a missing day, a repeated import, and a failed update. A provider can have different rules for accessible and archived logs. Verify the actual settings for this project. [Azure Monitor retention example](https://learn.microsoft.com/en-us/azure/azure-monitor/logs/data-retention-configure)

### Choose the record that proves the outcome

Choose an example that fits the owner's decision. Check which records the project actually keeps.

- **Orders in a SQL database.** Count each distinct order ID when the database commits its first confirmation. Use the confirmation time, store and status for the selected period. Check an independent sales record to catch duplicate order lines or payment attempts. [PostgreSQL transactions](https://www.postgresql.org/docs/current/tutorial-transactions.html)
- **Activity in Azure Cosmos DB.** Define which completed action makes an account active. Look for a saved activity record with the account, outcome and time. A background write can also update an item. Check which changes and dates the configured feed preserves. Keep missing activity history visible. [Azure Cosmos DB change feed modes](https://learn.microsoft.com/en-us/azure/cosmos-db/change-feed-modes)
- **Files in Azure Blob Storage.** A storage event can show that a file was created or replaced. For files processed successfully, look for the worker's recorded completion and usable output for that input version. Count each qualifying file version once, even if the worker retries. Check it against the completed job record. [Azure Blob Storage events](https://learn.microsoft.com/en-us/azure/event-grid/event-schema-blob-storage)
- **Records from an API.** Identify which accounts, dates and fields the permitted call can read. Check every page, the cutoff and any request limits. If a page is missing or the provider stops a read, mark the affected period incomplete. Record how to resume and check the total.

## Prepare the report

Prepare the final Phase 1 report after you finish each definition or record its exclusion. If the owner selected none, report the audit and the exclusions. If you made no recommendations, explain why.

Use the same version, scope, and evidence in the PDF and [register](register.md).

Include the application alerts and dashboards you found, even if the owner declined every KPI. List unavailable sources and the checks needed. A selection or decline leaves an existing dashboard or alert as you found it.

When there are several selected KPIs, open the PDF with a source map. Show each KPI, its source and its collection method. Mark proposed sources and methods. Give the update schedule in the assessment for that KPI.

Summarize what the owner learned and which decisions the results support. Show the decision cards, completed definitions, and declined cards with reasons. Group selected KPIs by category. Include the business rule and a worked example for each. The matching [register](register.md) preserves the exact calculation, sources, timestamps, and evidence. Label fictional examples.

Open each selected KPI with **KPI details**, a short overview for the owner. Directly below it, start the **Data Source & Implementation Assessment** on the same page. Show the current and proposed implementation together.

If the assessment continues, put the same KPI ID and rule version on each detail page. Finish that KPI before starting the next one.

For each important decision, give the observed counts, periods, and comparison first. Identify a possible explanation, a useful breakdown, and the action the owner could take.

If a comparison lacks evidence, show **Unknown** and name the next check. Cite public research separately from project findings. Include verification results and remaining limits.

For each selected rule version, map the journey, source page or operation, audience, and authorized display page. Give each rule a draft implementation prompt in the register. Link to a separate prompt file if requested.

Keep owner exclusions and their reasons separate from measures screened out during discovery. Record why each important measure was screened out.

Keep the first report at the application level. If the owner asks to expand 1 page, keep its parent KPI and give each new rule an identifier. Show what extra decision, field, or test each detail adds.

Make each prompt work in a new conversation. Identify the exact register file, version, KPI entry, and approval record to attach. If either record is missing, ask for it before editing.

With limited evidence, identify unverified pages, links, or data. Use a suggested implementation and an explicit next check. Describe existing reports and new rules separately.

Illustrate the relationship between a user action, its saved result, and the reported KPI. Label unverified links. When a comparison supports a chart, label its unit, period, and source. Use sanitized screen captures only when permitted. Label each with its source and state.

Use this process for **Phase 1 only**, a **full review**, or a **guided review**. Follow narrower requests for a short audit, draft, proposal, or verification. Keep partial work identified as such. A separate request for a dashboard from supplied KPIs can start in Phase 6.

## Build the private PDF

Check which details each reader may export. Keep the entire review in a private, versioned folder outside Git and the installed skill.

1. Prepare 1 temporary private input in JavaScript Object Notation (JSON). Include the completed decisions and supporting evidence.
2. Choose new output paths for both files in the same private version folder. The builder preserves existing files.
3. Generate the PDF and register together with the [package builder](../scripts/build_phase_one.py), Python 3, and ReportLab.

```text
python -B scripts/build_phase_one.py FINDINGS.json KPI-FINDINGS.pdf KPI-REGISTER.md
```

Run the command from the skill folder. Use absolute paths to the private files. Use these root fields for a new report.

| Field | Contents |
| --- | --- |
| `project`, `appType` | Safe project name and confirmed or provisional application type |
| `scope` | Task or role, environment, period, and time zone where known |
| `version`, `fictional` | Review version and a Boolean that identifies fictional data |
| `reportFormat` | Set to `dashboard-feed-v3` for every new report. Use the original format to reproduce an archived report. |
| `coverage`, `summary` | Sources examined, dates, coverage limits, and main finding |
| `tasks` | List of 1 to 100 audit sheets. Split conflicting rules across sheets if necessary. |
| `starterSet` | Optional on decision-card reports. Use Essential, Recommended or Custom for a grouped selection. Omit for individual interviews. |
| `decisionCards` | Every offered card in interview order, including declines. Use an empty list if nothing was offered. |
| `recommendations` | Selected KPIs with completed definitions. Use an empty list if none were selected. |
| `excluded` | Each declined KPI's `id`, `title`, and `reason`. Use **Owner declined. Reason not given.** if no reason was supplied. Use an empty list if none were declined. |
| `discovery` | The 7 lists below. |

Use unique KPI IDs across selections and exclusions, with up to 100 offered cards. For IDs and versions, use single spaces between words and leave no spaces at either end.

Archived `dashboard-feed-v1` inputs use their original nine feed fields. Archived `dashboard-feed-v2` inputs use 12 feed fields and the original 6 discovery lists. Earlier decision-card inputs also keep their original format. Older PDF-only inputs use the earlier two-path command.

For new reviews, include the v3 marker, the application monitoring inventory, all selected assessments, and both output paths.

Each `decisionCards` entry has 3 identifiers and 8 short text fields. Set `decisionId` to the stable card ID, `id` to the permanent KPI ID, and `version` to its rule version. The candidate with that KPI ID supplies the name and coverage status. Use `meaning` for the business meaning and reason, `track` for what it could track, and `example` for a fictional example. Set `filters`, `expansions`, `audience`, `source`, and `gap` to the proposed options, intended reader, known data, and limits. Preserve what the owner saw and the linked outcome for each card.

### Discovery input for the approval package

Give each entry a short `title`. The 100-entry limit for the other lists does not apply to `appMonitoring`. Include at least 1 journey and 1 business story. If evidence is insufficient, describe the intended journey and explain what remains **Unknown**. Record blocked or limited research in `discovery.researchLimit`. This text is required when `research` is empty.

| List | Other fields | What to record |
| --- | --- | --- |
| `journeys` | `actors`, `goal`, `start`, `ready`, `evidence` | Users, operators, record types, and the evidence of a visible or saved result. |
| `research` | `url`, `checked`, `fit`, `definition`, `kpis` | Give the public link, date checked as YYYY-MM-DD, reason it fits, definition it informs, and list of affected candidate IDs. Include the publication date if shown. Omit private link parameters. |
| `candidates` | `id`, `status`, `priority`, `question`, `outcome`, `rule`, `source`, `coverage`, `gap`, `risk`, `decision`, optional `offered` | Give the business question, qualifying outcome, coverage status, observed rule, fields, timestamps, access, history, verification, and gaps. Explain how someone could misread the result and why it has this priority. |
| `story` | `comparison`, `observation`, `interpretation`, `breakdown`, `decision`, `limits` | Give comparable counts, periods, groups, and rules. Explain the action and the limits of the comparison. |
| `pageMap` | `sourcePage`, `displayPage`, `audience`, `kpis`, optional `prompt` | Map each selected ID at least once. Use a list of audited IDs in `kpis`. For a draft change, use selected IDs only. Reference the full versioned prompt in the register. |
| `performance` | `id`, `boundaries`, `eligibility`, `calculation`, `coverage`, `outcomes`, `conditions`, `response` | For a selected journey measure, give both endpoints, unit, period, source, sample, conditions, and outcome rules. State the decision and action. |
| `appMonitoring` | `kind`, `scope`, `rule`, `source`, `audience`, `response`, `coverage` | Record existing alerts, dashboards, and source checks. Include at least 1 entry. |

Use `Alert`, `Dashboard`, or `Source check` for `kind`. Name each item in `title`. Identify the app, platform, and release in `scope`. Describe the measure, window, and any alert threshold in `rule`.

Identify the checked source and safe evidence. Name the receiving role, expected response, period examined, and any missing coverage.

Give each observed alert or dashboard its own row. Add named panel rows if one dashboard contains different rules that need separate entries.

Use a source check when access is blocked or a search finds no items. Describe what you could check. Keep these rows when the owner declines a KPI.

Use the same titles and IDs in the audit, selected definitions, exclusions, and page map. Give the builder the full source links and evidence references. Keep owner-facing descriptions concise. Use the technical fields for calculation details and draft change instructions.

Set priority to **Core**, **Supporting**, or **Not recommended**. Core and supporting entries default to offered. Use `"offered": false` for a useful diagnostic or a candidate outside the chosen starter set. Explain why in `decision`. A **Not recommended** entry defaults to unoffered. Each offered entry needs a completed definition or an owner decline.

### Audit and definition fields

Give each audit sheet these text fields.

| Field | Contents |
| --- | --- |
| `title`, `action` | Task identifier and name, then the user action |
| `saved`, `reported` | Evidence of the saved outcome and current report |
| `rule`, `check` | Current definition, rule version, results, and evidence references |
| `gap`, `next` | Missing evidence, practical effect, and next check |

Give each selected KPI these text fields.

| Field | Contents |
| --- | --- |
| `id`, `title`, `version`, `category` | Stable identifier, KPI name, proposed rule version, and category |
| `status` | Summarize the candidate's coverage classification and its evidence. Include the value if known. |
| `definition`, `calculation`, `population` | Final rule in business terms, exact calculation and unit, then eligible records. Include relevant thresholds. |
| `period`, `timezone` | Reporting window and cutoff, then the applicable time zone. |
| `filters`, `exclusions` | Confirmed breakdowns and filters, then which eligible records to omit. Record when none apply. |
| `page`, `audience` | Display page and intended reader. Label unverified locations. |
| `sourceSummary`, `source` | Final source in the owner's words, then technical records, fields, timestamps, links, and evidence IDs. Identify any proposed source. |
| `implementation` | App-specific steps to calculate the KPI and show it to the right reader |
| `dashboardFeed` | The required feed plan for this selected KPI. Use the fields below. |
| `action`, `example` | Purpose and decision the result supports, then a worked example with inputs and expected result |
| `test` | Steps to check that the KPI gives the expected result |
| `gap` | Measurement gaps and their effect, or the finding that no known gap affects this rule |
| Optional `notes` | Relevant earlier choices the owner confirmed and their scope. |
| `revisedFrom` for a changed version | Keep the card as offered. Set this field to the offered version when the final definition uses a different version. Include the owner's change in `notes`. Preserve intermediate versions in the private history. |

For a v3 or v2 `dashboardFeed`, supply all 12 fields below. The three fields added in v2 are `collection`, `resultStore`, and `retrieval`. Use one printable paragraph of up to 300 characters per field. Describe the records in the owner's words for the PDF. Keep exact field names in the register's technical `source` entry. Use safe evidence references. A missing source still needs an assessment.

| Fields | What to record |
| --- | --- |
| `current`, `source` | Explain current coverage and its evidence. Name the source that proves the outcome, the producing layer, record, fields, scope, and gaps. Label a possible source. |
| `collection`, `proposed` | Name the method that reads or receives qualifying records. Describe the change required, or explain why the current method is sufficient. Use the selected KPI's `calculation` for the exact computation. |
| `refresh` | Give the update schedule, cutoff, expected delay, and rule for a stale result. |
| `resultStore`, `retrieval` | Name the location of historical KPI results and what one saved row represents. Explain how the authorized dashboard gets results for its scope, rule and period. Identify proposed stores or reads. |
| `history`, `backfill` | Current retention, verified coverage, and requested window. Identify recoverable dates, permanent gaps, and the first complete period. |
| `infrastructure` | Name the existing service the app feed can reuse, or the dependency that blocks it. Record limits and any decision needed outside the application review. |
| `operations`, `verification` | Who monitors and repairs the feed. How to detect stale data, replay safely, and reconcile results with independent evidence. |

Use the same KPI identifiers and rule versions in the register, PDF, and draft implementation prompts. Record report approval separately so the owner can identify the exact files they approved.

The diagram shows 3 checks in order. If you cannot link 2 steps, write **Link unverified** in the affected step. Equal totals alone cannot prove a link.

Use short paragraphs and printable Windows-1252 text. Put longer instructions in the matching register. For other characters, use a trusted local PDF tool with a suitable font.

## Check and deliver

1. Render every PDF page locally. Read the headings, body text, diagram labels, and footer. Make sure that all text fits and uses the [language guide](language.md).
2. Compare the PDF with the register and the private decision history. Check the report version, card IDs, KPI IDs, offered rule versions, Yes/No decisions, definitions, reasons, and evidence. Check each assessment from current coverage through independent verification. Compare mappings with the prior version on revision. Check the stories, filters, illustrations, page map, and prompt references. Examine the file properties for private details.
3. Remove temporary inputs and page images you created after the check.
4. Give the owner a short summary in chat from the exact PDF you inspected. Check the counts against its matching register. Use only findings the reader may receive.
5. Identify that version and link both files. State how many pages you inspected. Record the version, scope, paths, and inspection result in the private `STATUS.md`.
6. Set the status to **Awaiting Phase 1 report approval**. After the summary and links, ask “Do you approve Phase 1 report version 3 and its matching KPI register?” Substitute the actual version. Wait for the owner's answer.

Start the summary with the report version and what the review covered. State how many KPIs the owner selected and declined. Mention the most useful measures or the main audit finding if the owner selected none.

Explain what the evidence supports, an important gap and its effect, and the decision or next check the report supports. Use the period and unit when you cite a result. Label proposed rules and fictional examples. If no value could be verified, say what remains **Unknown**. A summary of the file contents alone does not tell the owner what the review found.

Keep Phase 1 open until the owner explicitly approves the exact version you presented. Silence, a selection of **Yes** for a KPI, or a request for edits leaves approval open.

For corrections, keep the old files and issue a new version of both. Render and inspect every page. Summarize the revised findings and identify what changed. Present the new pair for approval.

Record the owner's approval, date, scope, version, and both file paths. Approval covers the report only. App changes, commits, pushes, and deployment each need their own applicable authorization. For **Phase 1 only**, stop after approval. For a guided review, the approved pair is the input to [Phase 2](review.md).

If export is restricted or the owner requests chat only, share permitted findings in chat. Keep the final report step open.

If generation, rendering, or inspection fails, identify what remains unfinished. Submit the final pair for approval only after inspection. Keep private material in permitted local tools.
