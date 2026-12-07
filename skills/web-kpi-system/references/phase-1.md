# Phase 1 · Define and audit the system

Start with the owner's description of the app. If it is missing, ask what people use the app to do. Ask who uses it if that affects the measures or the pages they can see.

Identify the application type, user goals, important pages, and permitted access. Match the [starting rules](selection.md) to the work the application supports. Use more than one type if necessary.

## Prepare the report

Write the first finding for someone who runs the app alone. Name the page. Say what it shows today, what the number means, and what to do next.

For each proposed KPI, give the counting rule in words. Give a short example if it helps explain the rule. Put code, exact fields, and longer tests in the matching register.

1. Examine the project within the permitted scope. Identify existing key performance indicators (KPIs) by page, category, and version.
2. Follow each user action to its saved outcome and any existing report. Identify the evidence for each link.
3. Compare the existing rules with the high-level KPIs that suit this application. Lead with the measures that guide an owner decision.
4. For each recommendation, name the page to modify, the reader, the saved data, and the calculation. Mark proposed pages explicitly.
5. Give each KPI a stable identifier and rule version. Record its current status, implementation steps, an acceptance test, and the owner action.
6. Include the proposed rule for time, scope, retries, exclusions, and missing records. Keep unknown thresholds open for phase 2.
7. Write a draft phase 3 prompt for each KPI in the [register](register.md) or `KPI-IMPLEMENTATION-PROMPTS.md`. Include the page, rule version, sources, steps, and test.
8. Deliver the illustrated report in Portable Document Format (PDF) and its matching register. Use the same version, scope, and evidence in both.

Keep the first report at the application level. If the owner asks to expand 1 page, keep its parent KPI and give each new rule an identifier. Show what extra decision, field, or test each detail adds.

Make each prompt work in a new conversation. Identify the exact register file, version, KPI entry, and approval record to attach. If either record is missing, ask for it before editing.

With limited evidence, identify unverified pages, links, or data. Use a suggested implementation and an explicit next check. Describe existing reports and new rules separately.

Label a screen capture with its source and state. Use sanitized crops only if permitted. The diagram can show known records even if the project has no dashboard.

Use this report for **Phase 1 only**, a **full review**, or a **guided review**, including drafts. Follow narrower requests for a short audit, a proposal, or a verification. A direct build from known KPIs can start in phase 6.

## Build the private PDF

Check which details each reader may export. Prepare a private versioned folder. Keep project data outside the installed skill.

1. Save the matching register as `KPI-REGISTER.md`.
2. Prepare a temporary private input in JavaScript Object Notation (JSON).
3. Run the [PDF builder](../scripts/build_phase_one.py) with Python 3 and ReportLab.
4. Use new output paths. The builder preserves existing files.

```text
python -B scripts/build_phase_one.py FINDINGS.json KPI-FINDINGS.pdf
```

Run the command from the skill folder. Use absolute paths to the private files. Use these root fields for a new report.

| Field | Contents |
| --- | --- |
| `project`, `appType` | Safe project name and confirmed or provisional application type |
| `scope` | Task or role, environment, period, and time zone where known |
| `version`, `fictional` | Review version and a Boolean that identifies fictional data |
| `coverage`, `summary` | Sources examined, dates, coverage limits, and key finding |
| `tasks` | List of 1 to 100 audit sheets. Split conflicting rules across sheets if necessary. |
| `recommendations` | Up to 100 KPI proposals in priority order. The owner sees each proposal on its own sheet. |

If no KPI suits the permitted scope, explain why in `summary` and supply an empty recommendations list. Earlier inputs without both new fields still produce audit sheets. Use the current format for a new phase 1 review.

Give each audit sheet these text fields.

| Field | Contents |
| --- | --- |
| `title`, `action` | Task identifier and name, then the user action |
| `saved`, `reported` | Evidence of the saved outcome and current report |
| `rule`, `check` | Current definition, rule version, results, and evidence references |
| `gap`, `next` | Missing evidence, practical effect, and next check |

Give each proposal these text fields.

| Field | Contents |
| --- | --- |
| `id`, `title`, `version`, `category` | Stable identifier, KPI name, proposed rule version, and category |
| `status` | Existing, different rule, can calculate, data missing, or unknown. Add evidence and value if known. |
| `definition` | Counting rule, population, unit, period, exclusions, and threshold if applicable |
| `page` | Page or service and the authorized reader. Label unverified locations. |
| `source` | Required data fields, links, and evidence identifiers |
| `implementation` | App-specific steps to calculate the KPI and show it to the right reader |
| `test`, `action` | Sample inputs and expected result, then what the owner can do with that result |

Use the same KPI identifiers and rules in the register, PDF, and implementation prompts. The builder marks each proposal **Pending review**. Approval occurs in phase 2.

The diagram shows 3 checks in order. If you cannot link 2 steps, write **Link unverified** in the affected step. Equal totals alone cannot prove a link.

Use short paragraphs and printable Windows-1252 text. Put longer instructions in the matching register. For other characters, use a trusted local PDF tool with a suitable font.

## Check and deliver

1. Render every PDF page locally. Read the headings, body text, diagram labels, and footer. Make sure that all text fits and uses the [language guide](language.md).
2. Compare each diagram, count, rule, page, and implementation step with the register. Examine the file properties for private details.
3. Remove temporary inputs and page images you created after the check.
4. Link the checked PDF and matching register for their permitted readers. State how many PDF pages you inspected.
5. Record the version, scope, paths, and next phase in the private `STATUS.md`.

For **Phase 1 only**, stop here. Supply a continuation prompt with the actual report version and scope.

> Use the phase 1 register to start phase 2. Show me the first KPI, its proposed page, and its counting rule.

For a full review, continue to phase 2 with the first open decision. Preserve the phase 1 files when you record decisions. Apply changes in phase 3 only within the approved implementation scope.

If export is restricted or the owner requests chat only, share permitted findings in chat. If generation or inspection fails, identify the unfinished step. Never upload private material to an online converter.
