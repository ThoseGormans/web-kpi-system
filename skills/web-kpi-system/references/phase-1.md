# Phase 1 · Define and audit the system

## Discover what would help the owner

1. Start with the business decisions. Who uses the app, what do they come to do, and what result matters to them? Use the owner's description and [permitted project evidence](investigation.md). Ask only about unresolved facts that affect a measure.
2. Map the main journeys, operators, records, and relationships. For each journey, identify the goal, starting action, and evidence of a usable result or completed task.
3. [Research suitable measures](selection.md#research-suitable-measures) for general app health, domain outcomes, and [performance and reliability](performance.md). Open authoritative sources. Record the source, public link, date checked, suggested definition, affected KPI IDs, and reason it fits this decision. Keep private project details out of searches. Record restricted or unavailable research.
4. Audit existing reports and tracking for each candidate, including journeys with no dashboard. Check the current rule, fields, timestamps, access, history, and coverage. Describe what the source can prove and how someone could misread the result.
5. Assign **Existing**, **Different rule**, **Can calculate**, **Data missing**, **Unknown**, or **Does not apply** under the [coverage rules](selection.md#compare-expected-measures-with-current-kpis). If a search finds no matching measure, write **not found in the sources checked** and name those sources. Use project evidence to establish whether the proposed rule can be calculated.
6. Give each candidate a permanent KPI ID. Recommend a small core set by business value. Identify the reader, question, decision, and action. Keep useful candidates with missing data. Explain each important omission and keep diagnostic timings with the outcome they help explain.

Consider which comparisons would explain growth, first useful results, continued use, task quality, or failure. Compare like periods, populations, definitions, and operating conditions. Label observations, interpretations, and evidence gaps. A trend alone cannot establish a cause.

Keep the candidate audit and interview notes private and outside Git. Complete discovery and the selected definitions before discussing, drafting, or generating the PDF. If the owner defers report work, pause there until asked to resume.

## Present one recommendation

Use 1 short business decision card per recommendation. Assign its ID when first offered, for example **dc01**, **dc02**. Link it to the permanent KPI ID and the proposed rule version. Keep that mapping after a decline, pause, change of order, or report revision. Give a changed rule a new version and retain its history. Never recycle a card or KPI ID for a different measure.

On the first card, explain why this measure comes first in the existing `meaning` field. Name the owner's next decision and the outcome that would help them make it. Use one sentence. This explanation adds no interview question.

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

Show the coverage label on every card, including **Unknown**. Use **No useful filter identified** or **No expansion proposed** when appropriate. Clearly identify suggested sources and unverified possibilities. Leave the choices on the card until the owner selects **Yes**.

Use this exact question and offer the two answers shown.

> Do you want to define this KPI?
>
> Yes / No

Wait for the answer. For **No**, record the card ID, KPI ID, name, rule version offered, and the owner's reason if given. Otherwise record **Owner declined. Reason not given.** Move to the next card. A screened-out candidate has no owner decision. For an unclear answer, leave this card open. **Yes** permits definition work for this KPI only.

## Define the selected KPI

Ask one definition question per turn. First explain the proposed setting in plain words and how it affects the result. Give the owner a choice, then wait. For example, explain that an automatic cart refresh can reset a clock without a shopper taking action. Then ask which action should reset the idle time.

Work through these settings for the current KPI.

| Setting | What to settle |
| --- | --- |
| Qualifying outcome | The event or record that proves the task met its completion or ready condition. |
| Calculation | The unit, counting steps, and treatment of retries, duplicate events, and missing evidence. For a rate, define both counts. |
| Eligible population | Which records or people can enter the calculation. |
| Period and time zone | Choose the reporting window, cutoff, event time, and time zone. Explain a boundary that could change the count. |
| Filters and expansions | Settle the useful, permitted filters for this version. Record deferred options. Give any separately selected new rule its own card and KPI ID. |
| Source and coverage | Identify the record that proves the outcome, what the data covers, and how missing evidence affects the result. Give the final source in business terms. Keep exact fields and timestamps in the technical entry. |
| Audience | Who may see the result and whose records that person may see. |
| Display page | Where the permitted reader should see the result. Identify the page or service that records the activity separately. |
| Exclusions | Which otherwise eligible records to leave out and why. Record when none apply. |

Save each answer under the decision card, KPI ID, and rule version. If the owner answers a later question early, keep it as a note. When that setting comes up, state the earlier answer and its effect.

Reuse a clear choice for this KPI or for all KPIs in scope. Confirm it in the summary. For example, “Only I should see all totals” sets the audience for each measure. If the earlier note is tentative or specific to a different KPI, ask whether it applies here. Wait for that answer before asking another question. If the owner changes a setting, keep the earlier note and update the affected example.

For a geographic filter, name what the place describes. An account holder's home, a property, a service area, and a session location can differ. An approximate network location cannot establish a person's residence. Confirm the source, meaning, permitted use, and coverage before offering a geographic comparison. Use the least detailed permitted grouping that can answer the question. Keep unknown locations visible. Combine or withhold small or identifiable groups, including any revealed by totals or overlapping filters. Omit precise addresses, raw IP addresses, and individual coordinates from cards and reports.

For a timing or reliability measure, use the [journey measurement rules](performance.md). Explain the proposed boundaries and failure handling before each affected choice. Use the observed baseline when discussing targets. If it is missing, record the baseline check as the next action.

Read back the settled rule in business terms with a worked example, source, filters, audience, display page, and remaining gaps. Record the exact calculation separately. A definition can be complete while its current value is unknown. Resolve each required choice or record the owner's exclusion before presenting the next card. On pause, save the active card, rule version, selections, notes, open question, and queue position.

## Prepare the report

Prepare the final Phase 1 report only when each recommendation has a completed definition or a recorded exclusion. If none were selected, report the audit and the exclusions. If there were no recommendations, explain why. Use the same version, scope, and evidence in the PDF and [register](register.md).

Start the illustrated PDF with what the owner learned and which decisions the results support. Show the decision cards, completed definitions, and declined cards with reasons. Group selected KPIs by category. Include the business rule and a worked example for each. The matching [register](register.md) preserves the exact calculation, sources, timestamps, and evidence. Label fictional examples.

Tell the business story for each important decision. Give the observed counts, periods, and comparison first. Identify a possible explanation, a useful breakdown, and the action the owner could take. If a comparison lacks evidence, show **Unknown** and name the next check. Cite public research separately from project findings. Include verification results and remaining limits.

Include a page map that links the journey, source page or operation, audience, and authorized display page to each selected rule version. Include a ready-to-use draft implementation prompt for each selected rule in the register. Link to a separate prompt file if requested. Keep owner exclusions and their reasons separate from measures screened out during discovery. Record why each important measure was screened out.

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
| `coverage`, `summary` | Sources examined, dates, coverage limits, and key finding |
| `tasks` | List of 1 to 100 audit sheets. Split conflicting rules across sheets if necessary. |
| `decisionCards` | Every offered card in interview order, including declines. Use an empty list if nothing was offered. |
| `recommendations` | Selected KPIs with completed definitions. Use an empty list if none were selected. |
| `excluded` | Each declined KPI's `id`, `title`, and `reason`. Use **Owner declined. Reason not given.** if no reason was supplied. Use an empty list if none were declined. |
| `discovery` | The 6 lists below. |

Use unique KPI IDs across selections and exclusions, with up to 100 offered cards. For IDs and versions, use single spaces between words and leave no spaces at either end. Previous inputs can reproduce earlier PDF formats with the earlier two-path command. Use the complete current format and both output paths for a new final package.

Each `decisionCards` entry has 3 identifiers and 8 short text fields. Set `decisionId` to the stable card ID, `id` to the permanent KPI ID, and `version` to its rule version. The candidate with that KPI ID supplies the name and coverage status. Use `meaning` for the business meaning and reason, `track` for what it could track, and `example` for a fictional example. Set `filters`, `expansions`, `audience`, `source`, and `gap` to the proposed options, intended reader, known data, and limits. Preserve what the owner saw and the linked outcome for each card.

### Discovery input for the approval package

Give each entry a short `title`. Each list can hold up to 100 entries. Include at least 1 journey and 1 business story. If evidence is insufficient, describe the intended journey and explain what remains **Unknown**. Record blocked or limited research in `discovery.researchLimit`. This text is required when `research` is empty.

| List | Other fields | What to record |
| --- | --- | --- |
| `journeys` | `actors`, `goal`, `start`, `ready`, `evidence` | Users, operators, record types, and the evidence of a visible or saved result. |
| `research` | `url`, `checked`, `fit`, `definition`, `kpis` | Give the public link, date checked as YYYY-MM-DD, reason it fits, definition it informs, and list of affected candidate IDs. Include the publication date if shown. Omit private link parameters. |
| `candidates` | `id`, `status`, `priority`, `question`, `outcome`, `rule`, `source`, `coverage`, `gap`, `risk`, `decision`, optional `offered` | Give the business question, qualifying outcome, coverage status, observed rule, fields, timestamps, access, history, verification, and gaps. Explain how someone could misread the result and why it has this priority. |
| `story` | `comparison`, `observation`, `interpretation`, `breakdown`, `decision`, `limits` | Give comparable counts, periods, groups, and rules. Explain the action and the limits of the comparison. |
| `pageMap` | `sourcePage`, `displayPage`, `audience`, `kpis`, optional `prompt` | Map each selected ID at least once. Use a list of audited IDs in `kpis`. For a draft change, use selected IDs only. Reference the full versioned prompt in the register. |
| `performance` | `id`, `boundaries`, `eligibility`, `calculation`, `coverage`, `outcomes`, `conditions`, `response` | For a selected journey measure, give both endpoints, unit, period, source, sample, conditions, and outcome rules. State the decision and action. |

Use the same titles and IDs in the audit, selected definitions, exclusions, and page map. Give the builder the full source links and evidence references. Keep owner-facing descriptions concise. Use the technical fields for calculation details and draft change instructions.

Set priority to **Core**, **Supporting**, or **Not recommended**. Core and supporting entries default to offered. Use `"offered": false` for a useful diagnostic kept outside the interview. Explain why in `decision`. A **Not recommended** entry defaults to unoffered. Each offered entry needs a completed definition or an owner decline.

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
| `action`, `example` | Purpose and decision the result supports, then a worked example with inputs and expected result |
| `test` | Steps to check that the KPI gives the expected result |
| `gap` | Measurement gaps and their effect, or the finding that no known gap affects this rule |
| Optional `notes` | Relevant earlier choices the owner confirmed and their scope. |
| `revisedFrom` for a changed version | Keep the card as offered. Set this field to the offered version when the final definition uses a different version. Include the owner's change in `notes`. Preserve intermediate versions in the private history. |

Use the same KPI identifiers and rule versions in the register, PDF, and draft implementation prompts. Record report approval separately so the owner can identify the exact files they approved.

The diagram shows 3 checks in order. If you cannot link 2 steps, write **Link unverified** in the affected step. Equal totals alone cannot prove a link.

Use short paragraphs and printable Windows-1252 text. Put longer instructions in the matching register. For other characters, use a trusted local PDF tool with a suitable font.

## Check and deliver

1. Render every PDF page locally. Read the headings, body text, diagram labels, and footer. Make sure that all text fits and uses the [language guide](language.md).
2. Compare the PDF with the register and the private decision history. Check the report version, card IDs, KPI IDs, offered rule versions, Yes/No decisions, definitions, reasons, and evidence. Compare mappings with the prior version on revision. Check the stories, filters, illustrations, page map, and prompt references. Examine the file properties for private details.
3. Remove temporary inputs and page images you created after the check.
4. Identify the checked PDF and register by report version and paths. Link both files for their permitted readers. State how many pages you inspected. Record the version, scope, paths, and inspection result in the private `STATUS.md`.
5. Set the status to **Awaiting Phase 1 report approval**. Ask the owner explicitly, for example, “Do you approve Phase 1 report version 3 and its matching KPI register?” Use the actual version. Wait.

Keep Phase 1 open until the owner explicitly approves the exact version you presented. Silence, a selection of **Yes** for a KPI, or a request for edits leaves approval open. For corrections, preserve the old files, issue a new version of both files, render and inspect every page, and ask for approval of the new version.

Record the owner's approval, date, scope, version, and both file paths. Approval covers the report only. App changes, commits, pushes, and deployment each need their own applicable authorization. For **Phase 1 only**, stop after approval. For a guided review, the approved pair is the input to [Phase 2](review.md).

If export is restricted or the owner requests chat only, share permitted findings in chat and keep the final report step open. If generation, rendering, or inspection fails, state what remains unfinished. Submit the final pair for approval only after inspection. Keep private material in permitted local tools.
