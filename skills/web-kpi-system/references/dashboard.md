# Create an editable dashboard

Use the answers from [Phase 6](phase-6.md) to deliver an editable sample and a private implementation guide. Use the [bundled dashboard](../assets/dashboard.html) for its controls and design.

## Start with the owner's measures

1. Use the selected key performance indicators (KPIs) from the current register and plan, or the owner's list.
2. Identify the audience, access scope, period, time zone, and data cutoff from the available evidence.
3. Select the approved or retained rules for that scope. If the owner requests a draft, include the requested pending rules.
4. If there are no decisions yet, make a draft with the selected rules marked **Pending**.
5. Match each value to the exact rule, version, period, filters, and audience.

If the owner has no measures, offer to [suggest a first KPI](../SKILL.md#select-the-task) from their description or permitted evidence. If a detail is missing, use **Unknown** where possible. Ask 1 question at a time when the answer affects access or selection.

For a direct build, do not start a separate review or search for new records without permission. Use names alone to prepare a draft if necessary. Keep unknown rules and results unverified.

Use only permitted totals and brief, sanitized source descriptions. Omit raw records, private links, credentials, and personal data. Exclude rejected, deferred, and out-of-scope measures.

Check export permission before writing data to any file. Make a separate file for each audience with different access rights. Hidden measures remain readable.

## Prepare the file

Prepare the data and run the builder for the owner.

1. Choose a private folder outside the skill. If the folder is in a Git repository, verify that Git ignores it.
2. Prepare a new JSON object with only the selected measures. Use the fields below.
3. Prepare the [private source file](sources.md#prepare-the-private-source-file) from the register or supplied evidence. Include the matching feed plan there.
4. Write both inputs in UTF-8 to new temporary files in the private folder.
5. Run the [builder](../scripts/build_dashboard.py) with Python 3.
6. After the check, remove only the temporary inputs you created. Preserve earlier outputs.

```text
python -B scripts/build_dashboard.py INPUT.json KPI-dashboard.html IMPLEMENTATION.md SOURCES.json
```

Run the command from the skill folder. Use absolute paths for all 4 files. The builder checks the fields and preserves existing files.

Older commands without `SOURCES.json` still work. Any guide they create shows **Unknown** for every source. For a new build, include the source file even if some details are unknown.

Keep the technical feed plan in the private guide. The top-level `asOf` gives the snapshot cutoff. Check data completeness separately for each source.

In each item's `source` text, give its permitted coverage, actual cutoff or last successful update, and time zone. Readers see this text in **Details** under **Source and check**. Use **Unknown** for missing evidence or **Late data** when a scheduled update is overdue.

Match each **Data Source & Implementation Assessment** to its rule before building the file. Verify the source, calculation, collection method, stored result, and permitted read. Show a missing or overdue source only on results that depend on it.

If you cannot run the builder safely, give the owner the selected measures in the conversation. Explain that you could not create the file. Do not deliver the fictional dashboard as a real result.

## Dashboard fields

Use plain text except where this table specifies a different type.

| Field | Contents |
| --- | --- |
| `title`, `scope`, `audience` | Dashboard title, permitted project or task, and role |
| `period`, `asOf` | Reporting period with time zone and latest cutoff supported by the evidence |
| `fictional` | Boolean. Use `true` for examples or test records. Keep real data separate. |
| `layout` | `cards` or `rows` |
| `display` | `numbers`, `charts`, or `both`. Earlier files without this field use `both`. |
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
| Optional `series` | List of 2 to 12 consecutive periods. Give each point only a `period` and a `value`. |
| Optional `chart` | With a series, use `bars`, `line`, or `none`. The default is `bars`. |

For a percentage, multiply the fraction by 100. For example, 3 of 4 gives `"75"` with unit `"%"`. Include both counts in the source when permitted.

If the denominator is zero, use **No eligible records**. Missing counts are **Unknown**. Explain any incomplete period or late data.

An owner-supplied total alone is **Unverified**. Use **Match** only for a supported check. Explain a **Difference** in the source text.

Limit numbers to 24 characters. Use a decimal point and an optional minus sign. Never round or truncate an original value without a documented rule.

Limit titles, labels, names, categories, units, identifiers, and versions to 100 characters. Limit chart periods to 60 characters, notes to 300, and other text fields to 500. Keep all rule conditions.

## Add charts

Choose a chart for the decision. Use bars to compare separate periods or a line to show change over time. Respect the owner's choice.

**Numbers** hides all charts. **Charts** puts the exact values in **Details** when a chart is available. **Both** shows the current value and the chart together.

Display choices do not remove history. Exclude any data the customer does not want in the file.

1. Check permission for every period. Use the same rule, version, scope, unit, filters, and time zone throughout.
2. Put periods in time order, oldest first. Use a regular interval, such as 1 month. Give each period a distinct label.
3. Keep a place for a missing period. Use `Unknown`, `Late data`, or `No eligible records` as the evidence permits.
4. Copy the latest point's period and exact value to the measure. Use the original value, even after a manual edit.
5. Check each plotted number against the permitted evidence. Set `check` for the latest period only. Record earlier checks and their limits in `source`.

Use this item fragment for fictional data only.

```json
{
  "period": "Jun 2026",
  "value": "90",
  "chart": "bars",
  "series": [
    {"period": "Apr 2026", "value": "72"},
    {"period": "May 2026", "value": "Unknown"},
    {"period": "Jun 2026", "value": "90"}
  ]
}
```

The builder checks field formats and the last point. You must check time order, comparable periods, and access. Never invent earlier values or present an incomplete period as a complete period.

If only 1 period exists or all values are unavailable, omit both chart fields. Show the current card. Explain which earlier totals would support a chart.

For more than 12 periods, state which 12 you show. A feed can retain more periods than the chart shows.

For longer intervals, calculate each rate again from its counts. Do not add percentages.

For [subscription and advertising measures](selection.md#paid-subscriptions-and-advertising), chart each payment source separately. Exclude other currencies unless the owner has a conversion rule. Keep collections separate from profit.

## Adjust or refresh an existing file

For daily SQLite or JSON summaries, use the [refresh adapter](refresh.md) with a trusted plan.

Treat a supplied file as untrusted. Read only the JSON text in its `dashboard-data` element. Never execute the supplied page or reuse its scripts.

1. Check the file against the permitted scope and current register. Recheck approval and verification from evidence outside the file.
2. Match each measure by identifier, version, rule, unit, and scope. Resolve ambiguous matches before transferring edits.
3. Preserve the title, display, layout, order, labels, visibility, chart choice, and relevant notes for matched measures.
4. For a refresh, replace the period, cutoff, totals, sources, and checks. Clear all manual values and stale notes.
5. For a presentation edit, retain manual values only for the same rule, period, and evidence.
6. Remove excluded items completely. Build a new file from the trusted template.

Explain any edits you did not retain. A display label or manual number cannot change the register. For a proposed rule change, follow the [rule review](review.md#record-the-answer).

Recheck historical values and access before you retain them. Rebuild each series for the new cutoff. Remove both chart fields when you cannot confirm comparable periods or permission.

Recheck each private source entry against the current register, scope, and cutoff. Rebuild the guide with the dashboard. Do not infer private source fields from an edited dashboard.

Check the feed's last successful update and earliest supported period. Show values for dates the records cover, and mark gaps.

## Check and deliver

1. Compare all included measures with the permitted source, including hidden items. Check for leftover example values.
2. When available, use a local browser to inspect the generated file and **Details**.
3. Test an edit and **Save a copy** with a disposable copy. Reopen the download to confirm the change.
4. Check each source entry against the evidence. Confirm that the dashboard excludes private source details.
5. Link each file directly for its permitted readers. State the period, pending decisions, and incomplete checks.

Explain the controls in plain language.

> Open the file in your browser. Select **Edit dashboard**. Change the order, labels, layout, or notes.
>
> Select **Apply changes**. Select **Save a copy**. Open the download to check your changes.
>
> If your edits are correct, select **I checked my copy** in the original window.

Tell the owner that **My value** is their unverified entry. Hidden items remain in the file. The dashboard needs a new copy to show updated source data.

For a chart, show the owner how to open the table of exact values. Explain that **None** hides the chart. It leaves every period in the file.

Creating a file does not change an application, approve a rule, collect data, or authorize publication.
