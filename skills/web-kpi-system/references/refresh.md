# Refresh a private dashboard

Use this optional Python 3.9+ adapter for approved, whole UTC days. It makes a new offline HTML file and a matching Markdown guide. A dated file does not update itself. For a current view inside an app, follow the server steps below.

A refresh loads new values for the current rules. Use [Update my dashboard](phase-7.md) to find new measures after an app change. Use [Check my dashboard](phase-7.md#check-my-dashboard) to compare results with records.

## Inputs

1. Build a trusted [dashboard JSON plan](dashboard.md#dashboard-fields) from the current register. Include only permitted rules for this reader. Use Approved or Kept. Check export permission for hidden cards too. Copy approved layout choices from earlier edits. Use Unknown and Unverified for placeholder values. The adapter discards old numbers, notes, checks and manual edits.
2. Use an authorized SQLite database with a table named kpi_daily or a complete JSON export. The producer must verify completeness, timezone, tenant and correction rules. Use a different plan for another scope. Do not pass a browser-supplied plan or file path.
3. Run the following from the installed skill folder with private paths and the requested last completed day.

```sh
python -B scripts/refresh_dashboard.py PLAN.json DAILY.sqlite 2025-06-03 REPORT.html --days 3
```

The SQLite table needs scope, audience, fictional (integer 0 or 1) and the six text fields in each row below. Use a unique key on scope, audience, fictional, id, version and period. For a file or log pipeline, export the following JSON format with a .json extension. Never supply raw logs.

```json
{
  "scope": "Studio A",
  "audience": "Owner",
  "fictional": true,
  "rows": [
    {"id":"B1","version":"1","unit":"bookings","rule":"Count first confirmations.",
     "period":"2025-06-03","value":"3"}
  ]
}
```

Use ISO dates and numeric text or a dashboard status. Only a complete count can be zero. Mark overdue sources Late data. A missing day or version becomes Unknown. Duplicate selected rows and changed rules or units stop the refresh. The adapter reads 1 to 12 days, retains the approved order and visibility, and marks each new result Unverified. The cutoff names the requested window. Check the latest numeric day on each card. A row alone cannot prove the job completed.

Compare results with the records. For verified delivery, pass the reviewed data and updated private source map to [the builder](dashboard.md#prepare-the-file). The automatic guide lacks that independent evidence. Keep the previous good copy until checks pass.

## Connect a protected app

After the [hosting checks](hosting.md), the authorized Python server can import refresh from scripts/refresh_dashboard.py. Resolve the plan and database on the server from the signed-in role and tenant. Reject unauthorized requests before reading. Call refresh(plan, path, end, count) on each permitted read. Return only permitted aggregate fields to the app. Use private, uncached responses. Render text safely with the project's components. Never send the database, source map or credentials to the browser.

For other stacks implement the same contract in the approved server or reporting tool. Check stale and missing states, two scopes, denied reads, a late correction and a rerun before enabling scheduled reads. Keep the standalone template offline.
