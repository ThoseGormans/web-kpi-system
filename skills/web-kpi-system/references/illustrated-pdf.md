# Illustrated PDF builder format

Choose the export that fits the owner's request and the [recorded decisions](review.md#record-the-answer).

| Request | What to provide |
| --- | --- |
| Phase 1 findings | Export the [one-page summary](phase-1.md#build-the-private-pdf). For an illustrated baseline, use a local PDF tool to show the proposals and evidence. |
| Review with open or deferred choices | Use the [compact register](register.md) and its usual export. Keep undecided rules open. |
| Detailed package after Phase 2 | Use this builder when each offered KPI has an approved definition or an explicit decline. |
| Copy of an archived report | Reproduce the original format using the archived inputs. |
| [Maintenance findings](phase-7.md) | On request, export a dated update with the changes, new proposals and open checks. Preserve the prior report and its decisions. |

Never turn a deferral, an unanswered card or a missing feature into an owner decline.

Check which details each reader may export. Keep the entire review in a private, versioned folder outside Git and the installed skill.

1. Prepare 1 temporary private input in JavaScript Object Notation (JSON). Include the completed decisions and supporting evidence.
2. Choose new output paths for both files in the same private version folder. The builder preserves existing files.
3. Generate the PDF and register together with the [package builder](../scripts/build_phase_one.py), Python 3, and ReportLab.

For a current Phase 2 export, use the following command. Deliver it with the reviewed definitions, short plan, and actual decision log.

```text
python -B scripts/build_phase_one.py --phase-2 FINDINGS.json KPI-FINDINGS.pdf KPI-REGISTER.md
```

For an archived package, omit `--phase-2` and use the original input, report format and output arguments. For example, an archived PDF and register use this command.

```text
python -B scripts/build_phase_one.py FINDINGS.json KPI-FINDINGS.pdf KPI-REGISTER.md
```

Run the applicable command from the skill folder. Use absolute paths to the private files. Use these root fields for a new detailed report.

| Field | Contents |
| --- | --- |
| `project`, `appType` | Safe project name and confirmed or provisional application type |
| `scope` | Task or role, environment, period, and time zone where known |
| `version`, `fictional` | Review version and a Boolean that identifies fictional data |
| `reportFormat` | Set to `dashboard-feed-v3` for a new extended package. Use the original format to reproduce an archived report. |
| `coverage`, `summary` | Sources examined, dates, coverage limits, and main finding |
| `tasks` | List of 1 to 100 audit sheets. Split conflicting rules across sheets if necessary. |
| `starterSet` | For grouped selection use `Essential`, `Recommended` or `Custom`. Omit for individual review. |
| `decisionCards` | Every offered card in interview order, including declines. For grouped selection include the chosen rules and explicit declines only. Use an empty list if nothing was offered. |
| `recommendations` | Selected KPIs with completed definitions. Use an empty list if none were selected. |
| `excluded` | Each declined KPI's `id`, `title`, and `reason`. Use **Owner declined. Reason not given.** if no reason was supplied. Use an empty list if none were declined. |
| `discovery` | The 7 lists below. |

Use unique KPI IDs across selections and exclusions, with up to 100 offered cards. For IDs and versions, use single spaces between words and leave no spaces at either end.

Archived `dashboard-feed-v1` inputs use their original nine feed fields. Archived `dashboard-feed-v2` inputs use 12 feed fields and the original 6 discovery lists. Earlier decision-card inputs also keep their original format. Older PDF-only inputs use the earlier two-path command.

For a new extended package, include the v3 marker, the application monitoring inventory, all selected assessments, and both output paths.

The builder stores a historical coverage label in each candidate's `status`. Use **Existing**, **Different rule**, **Can calculate**, **Data missing**, **Unknown**, or **Does not apply**. Put the [feasibility label](selection.md#compare-expected-measures-with-current-kpis) and its evidence in `coverage`. Use the actual reviewed decisions for each ID. Keep unresolved choices in the draft. If a feed or dashboard decision is outside scope, record that in the applicable fields.

The Phase 2 export summarizes recorded decisions. Approval of a definition, the plan, and permission for Phase 3 local edits each have their own scope. Use the decision log to identify the actual authorizations. Keep historical approval labels when reproducing an archive.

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

Set priority to **Core**, **Supporting**, or **Not recommended**. Core and supporting entries default to offered. Use `"offered": false` for a useful diagnostic kept outside the interview or a candidate outside the chosen starter set. Explain why in `decision`. A **Not recommended** entry defaults to unoffered. Each offered entry needs a completed definition or an owner decline.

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

Render and inspect every page against the matching register. Link the exact PDF and register versions. Interpret any historical phase or approval labels using the actual decision log. Delivering an export gives no new implementation or release authority.
