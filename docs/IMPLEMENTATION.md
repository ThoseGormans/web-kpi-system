# How to put your dashboard online

[Overview](../README.md) · [Dashboard guide](DASHBOARD.md) · [Instructions for the assistant](../skills/web-kpi-system/references/hosting.md)

After **Phase 5 · Build the dashboard**, you can use the file offline. You need no hosting account for this choice.

To put the dashboard online, give your technical helper 2 private files.

- `KPI-dashboard.html` shows the layout and the key performance indicators (KPIs). Open **Details** for each source.
- `IMPLEMENTATION.md` lists the measures, rules, and checks. For online use, the assistant adds permitted source names and access requirements.

Check that you can export the contents of both files. If export is restricted, ask for a fictional sample and a protected app screen.

## Choose how people see the results

| Your goal | What the helper prepares |
| --- | --- |
| Share a fixed report privately | Put a dated copy behind the project's sign-in and access checks. Replace the copy when the totals change. |
| Show current results in your app | Build a dashboard screen in the app. The server checks access and returns the permitted totals at each update. |

Putting the file online does not connect it to your records. **Save a copy** downloads personal edits. It does not update the shared report.

## What does the helper need?

| Work | Facts to supply | Permission to confirm |
| --- | --- | --- |
| Prepare the plan | Project, rule versions, audience, update schedule | Which files the helper can read |
| Build and test | Test environment, data sources, access by role and account | Local changes and permitted test records |
| Release | Exact version, destination, release owner, previous working version | Separate authorization for that version and destination |

Approval of a KPI covers its definition only. Get separate permission for new tracking, paid resources, or access changes.

## Example handoff for Elm Bulletin

The [service example](CHART-EXAMPLES.md) uses fictional records. All 3 rules remain pending. No one has authorized a release.

For a fixed report, use the trusted template to build a fresh copy with permitted totals for 1 audience. Remove all fictional values and unauthorized history. Hiding a measure leaves it in the file.

For a live screen, use the service's payment and refund records as the source. The server links refunds to payments and payments to subscriptions or ads. It calculates monthly totals in Coordinated Universal Time (UTC) and US dollars (USD).

| Measure | Proposed server calculation | June 2026 test result |
| --- | --- | ---: |
| P1 · Subscription fees collected | Add settled subscription fees. Subtract confirmed subscription refunds. | 1200 USD |
| P2 · Ad payments received | Add settled advertiser payments. Subtract confirmed ad refunds. | 350 USD |
| P3 · Paying subscriptions | Count each subscription once if the service kept part or all of a fee settled that month. | 120 subscriptions |

Use the settlement month for payments and the confirmation month for refunds. Exclude tax and unpaid amounts. Show collections before costs.

For P3, check the fees at the cutoff. In June, 123 subscriptions paid and 3 received full refunds. That leaves 120 paying subscriptions.

Send only permitted totals, units, periods, and the data cutoff to the screen. Show **Unknown** for missing data. Keep individual payment records on the server.

## Protect access and secrets

Check the user's role and account on every request, including direct file links. Keep private reports out of public storage and shared caches. You cannot revoke copies that people already downloaded.

An environment variable names a setting for the server. For example, `KPI_TIME_ZONE` can contain `UTC`. `KPI_DATA_SECRET_REF` can identify a secret in a protected store such as Azure Key Vault.

These names are examples. Use the project's own settings. If the server needs a secret, its trusted app identity reads it from the store.

Give that identity only the read access it needs. Keep secret values out of browser code, dashboard files, logs, and chat.

## Test and release

1. Compare the test screen with the offline layout.
2. Check the totals against an independent count.
3. Check that the server denies access without sign-in, with the wrong role, or from another account.
4. Record how to restore the previous version or disable a new dashboard.
5. After successful tests and separate release authorization, use the project's deployment tools for the agreed version and destination.
6. Verify the deployed version, access checks, totals, and cutoff.
7. If a release check fails, follow the agreed rollback procedure.
8. Record the active version, destination, test results, unresolved issues, and next action.

## Requests you can copy

> Prepare a plan to share a private monthly report. Tell me who could download it. Do not publish it.

> Plan a live dashboard inside my app. Show where each total comes from and which permissions are missing. Leave my app unchanged.

When you are ready, ask the assistant to show each proposed change before you authorize it.

> Show me the server settings and the secret names for our test app. Explain what each change does. Leave the settings unchanged.

> Show me the dashboard version, test results, destination, and recovery plan. Wait for my release decision.

You can authorize the named operations separately in the same conversation. The assistant uses the project's approved tools. If it lacks access, it identifies the operation your authorized helper must complete.

For Azure App Service, see [how the server reads a secret from Azure Key Vault](https://learn.microsoft.com/en-us/azure/app-service/app-service-key-vault-references).
