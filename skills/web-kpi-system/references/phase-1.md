# Phase 1 · Deliver the findings

Give the owner an illustrated report in Portable Document Format (PDF) and a matching key performance indicator (KPI) register. Deliver them at the end of phase 1, before proposals, decisions, or a dashboard.

This step applies to **Phase 1 only**, **full review**, and **guided review**, including drafts. For a short audit, proposal, or verification, follow the requested scope. A direct build from known KPIs can start in phase 5.

## Prepare the report

1. Check the permitted readers, evidence, and export rights for each file. Use only details those readers may copy.
2. Save the initial [register](register.md) in a private versioned folder as `KPI-REGISTER.md`.
3. Use the same project, version, period, filters, and scope in `KPI-FINDINGS.pdf`.
4. Show how each user action relates to a saved outcome and an existing report. Label unknown links.
5. Identify existing rules by category, identifier, and version. Include observed totals, independent checks, differences, and gaps.
6. Link each finding to evidence in the register by its identifier. State how many tasks and sources you examined.
7. Name the next check the owner can make. Keep new KPI proposals and approvals out of this report.

If no KPI exists, show the tasks and records you found. Distinguish confirmed absence from limited access. If you have only notes, label them as supplied evidence.

Illustrate the task with a labeled diagram. If a permitted screen detail explains a finding, include a sanitized crop or reference it in the register. Never present an illustration as an observed screen.

## Build the private PDF

Perform these steps for the owner. Use the [PDF builder](../scripts/build_phase_one.py) with Python 3 and ReportLab when available.

1. Prepare 1 temporary private input in JavaScript Object Notation (JSON).
2. Run the command below from the skill folder with absolute paths outside the skill.
3. Keep earlier versions. The builder refuses to replace an existing file.

```text
python -B scripts/build_phase_one.py FINDINGS.json KPI-FINDINGS.pdf
```

Use exactly these fields in the input.

| Field | Contents |
| --- | --- |
| `project` | Safe project name |
| `scope` | Task or role, environment, period, and time zone where known |
| `version` | Review version from the initial register |
| `fictional` | `true` for fictional records or examples, otherwise `false` |
| `coverage` | Evidence version, number examined, total discovered, and important limits |
| `summary` | Most important phase 1 finding |
| `tasks` | List of 1 to 100 sheets. Use separate sheets for conflicting rules when necessary. |

Give each sheet these text fields.

| Field | Contents |
| --- | --- |
| `title` | Task name and identifier from the register |
| `action` | What the user does on the website or app |
| `saved` | What confirms the outcome and which source holds the record |
| `reported` | What the existing report shows, or what you know about its absence |
| `rule` | Current KPI identifier, version, category, and counting rule if known |
| `check` | Independent check, result, and evidence references |
| `gap` | Missing evidence, differences, and practical effect |
| `next` | Next check or handoff to phase 2 |

Use short paragraphs of plain text. Aim for 50 characters in names, 16 in the version, and 120 in the scope. Aim for 160 characters in each remaining text field.

The diagram shows 3 checks in order. If you cannot link 2 steps, write **Link unverified** in the affected step. Equal totals alone cannot prove a link.

The builder does not open an app or read source records. If the text cannot fit, split the finding across sheets.

The bundled font supports printable Windows-1252 text. If a label needs other characters, use a trusted local tool with a suitable font. Preserve exact permitted labels in the register.

If ReportLab is unavailable, use another trusted local PDF tool.

## Check and deliver

1. Render every page of the saved PDF locally. Inspect each page for missing text, overlap, clipped labels, and legibility.
2. Compare each diagram, number, finding, and reference with the initial register. Check file properties for private details.
3. Remove temporary inputs and page images you created after the check.
4. Link the checked PDF and register directly for their permitted readers. State how many PDF pages you inspected.
5. Record the review version, scope, file locations, and next phase in the private `STATUS.md` file.

Keep the phase 1 register unchanged. Use a new version for proposals and decisions.

For **Phase 1 only**, stop here. Give the owner a continuation request with the actual version and scope.

> Continue to phase 2 from this register. Suggest which results to track first and explain why.

For a full review, continue without a new approval question. The report cannot approve a rule, connection, or release.

If the owner requests chat only or prohibits export, do not create files or copies of restricted evidence. If generation or inspection fails, identify the unfinished step. Show only permitted findings and continue other requested work.

Never describe a missing or unchecked PDF as ready. Never upload private material to an online converter.
