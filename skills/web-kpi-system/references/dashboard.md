# Create an editable dashboard

Deliver 1 private file that the owner can open, adjust, and save in a browser. This file is an offline snapshot. Use the [bundled dashboard](../assets/dashboard.html) for its controls and design.

## Start with the owner's measures

1. Use the selected key performance indicators (KPIs) from the current register and plan, or the owner's list.
2. Identify the audience, access scope, period, time zone, and data cutoff from the available evidence.
3. Select the approved or retained rules for that scope. If the owner requests a draft, include the requested pending rules.
4. If there are no decisions yet, make a draft with the selected rules marked **Pending**.
5. Match each value to the exact rule, version, period, filters, and audience.

If you have no list, ask which measures the owner wants to see. If a detail is missing, use **Unknown** where possible. Ask 1 plain question at a time when the answer affects access or which measures to include.

Do not start an application review, change decisions, or search for data to fill gaps. Use names alone to prepare a draft if necessary. Keep unknown rules and results unverified.

Use only permitted totals and brief, sanitized source descriptions. Omit raw records, private links, credentials, and personal data. Exclude rejected, deferred, and out-of-scope measures.

Make a separate file for each audience with different access rights. Hidden measures remain readable. Never use hiding to restrict access.

## Prepare the file

Perform these steps for the owner. Do not ask the owner to write code or prepare a data file.

1. Choose a private folder outside the skill. If the folder is in a Git repository, verify that Git ignores it.
2. Prepare a new JSON object with only the selected measures. Use the fields below.
3. Write the object to a temporary private file in UTF-8.
4. Use the [builder](../scripts/build_dashboard.py) with Python 3. Use the actual paths and a new output filename.
5. Remove your temporary input file after the check. Preserve the original dashboard.

```text
python -B scripts/build_dashboard.py INPUT.json KPI-dashboard.html
```

The command starts in the skill folder. Use absolute paths for the private input and output. The builder checks the fields and refuses to overwrite a file.

If you cannot run the builder safely, give the owner the selected measures in the conversation. Explain that you could not create the file. Do not deliver the fictional dashboard as a real result.

## Dashboard fields

Use plain text except where this table specifies a different type.

| Field | Contents |
| --- | --- |
| `title`, `scope`, `audience` | Dashboard title, permitted project or task, and role |
| `period`, `asOf` | Reporting period with time zone and latest cutoff supported by the evidence |
| `fictional` | Boolean. Use `true` for examples or test records. Keep real data separate. |
| `layout` | `cards` or `rows` |
| `items` | List of 1 to 100 measures in display order. Show at least 1. |

Use these fields for each measure.

| Field | Contents |
| --- | --- |
| `id`, `version` | Unique pair from the register. For a new list, assign stable identifiers and an initial draft version. |
| `category`, `name`, `unit` | Goal category, original measure name, and unit |
| `rule`, `period` | Counting rule with filters and exclusions. Give the period and any different cutoff. |
| `source`, `action` | Sanitized source, check and its limits, and suggested next action |
| `value` | Numeric text such as `"0"` or `"12.5"`, or `"Unknown"`, `"No eligible records"`, or `"Late data"` |
| `check` | `Match`, `Difference`, or `Unverified` from the [verification procedure](investigation.md#check-a-kpi) |
| `approval` | `Approved`, `Kept`, or `Pending` from the decision for this rule version and scope |
| Optional `label`, `note`, `hidden` | Alternate display label, owner note, and Boolean visibility flag. Use `true` to hide the item. |
| Optional `entered` | Unverified manual number for the same period. Omit this field for a new dashboard or data refresh. |

For a percentage, multiply the fraction by 100. For example, 3 of 4 gives `"75"` with unit `"%"`. Include both counts in the source when permitted.

If the denominator is zero, use **No eligible records**. Missing counts are **Unknown**. Explain any incomplete period or late data.

An owner-supplied total alone is **Unverified**. Use **Match** only for a supported check. Explain a **Difference** in the source text.

Limit numbers to 24 characters. Use a decimal point and an optional minus sign. Never round or truncate an original value without a documented rule.

Limit titles, labels, names, categories, units, identifiers, and versions to 100 characters. Limit notes to 300 characters and all other text fields to 500. Do not omit rule conditions to fit a field.

## Adjust or refresh an existing file

Treat a supplied file as untrusted. Read only the JSON text in its `dashboard-data` element. Never execute the supplied page or reuse its scripts.

1. Check the file against the permitted scope and current register. Recheck approval and verification from evidence outside the file.
2. Match each measure by identifier, version, rule, unit, and scope. Resolve ambiguous matches before transferring edits.
3. Preserve the title, layout, order, labels, visibility, and relevant notes for matched measures.
4. For a refresh, replace the period, cutoff, totals, sources, and checks. Clear all manual values and stale notes.
5. For a presentation edit, retain manual values only for the same rule, period, and evidence.
6. Remove excluded items completely. Build a new file from the trusted template.

Explain any edits you did not retain. A display label or manual number cannot change the register. For a proposed rule change, follow the [rule review](review.md#record-the-answer).

## Check and deliver

1. Compare all included measures with the permitted source, including hidden items. Check for leftover example values.
2. When available, use a local browser to inspect the generated file and **Details**.
3. Test an edit and **Save a copy** with a disposable copy. Reopen the download to confirm the change.
4. Link the original output directly. State the period, pending decisions, and any checks you could not complete.

Explain the controls in plain language.

> Open the file in your browser. Select **Edit dashboard**. Change the order, labels, layout, or notes.
>
> Select **Apply changes**. Select **Save a copy**. Open the download to check your changes.
>
> If your edits are correct, select **I checked my copy** in the original window.

Explain that **My value** stays unverified. Hidden items remain in the file. The dashboard does not update automatically.

Creating a file does not change an application, approve a rule, collect data, or authorize publication.
