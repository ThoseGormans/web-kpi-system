# How to use your implementation guide

[Overview](../README.md) · [Dashboard guide](DASHBOARD.md) · [Instructions for the assistant](../skills/web-kpi-system/references/hosting.md)

If you built your site or app alone, start by checking 1 result. You can do this offline before you decide whether to set up automatic updates.

If you have no dashboard yet, [start your first review](BEGINNERS-GUIDE.md#start-the-guided-review). In phase 6, you can request a sample dashboard. The assistant then prepares 2 private files.

- `KPI-dashboard.html` shows your key performance indicators (KPIs). Open **Details** for a short description of each source.
- `IMPLEMENTATION.md` explains how to obtain, check, and update each result.

Check your permission to export the contents of each file before you make a copy. If export is restricted, ask for a fictional sample and a plan for a protected app screen.

## Add the approved KPI to an app page

Use the implementation prompt prepared in phase 1. In phase 2, approve its KPI rule, page, and users. Identify the exact scope the assistant may implement locally.

In phase 3, implement the approved calculation and display on the specified page. In phase 4, check the result against an independent count and test permissions. Fix and retest confirmed defects within scope.

For phase 5, name the authorized test environment and version. After release, inspect the expected result there using the agreed account. Record your acceptance or the changes still needed.

If you choose a sample dashboard in phase 6, use the source instructions below. You can also request the file directly from a saved review.

## Find the source of a KPI

Start with the [phase 1 findings](BEGINNERS-GUIDE.md#read-your-phase-1-findings) and the matching `KPI-REGISTER.md`. In phase 6, your guide uses the source evidence for the selected KPIs, rule versions, and audience.

Sources can include database records, stored files, logs, and reports. An application programming interface (API) can give the server access to these records.

| Source status | What the evidence shows |
| --- | --- |
| **Traced** | The evidence identifies the records, how to read them, and how to calculate the result. |
| **Partial** | The evidence identifies a possible source, but a required field or step is unclear. |
| **Unknown** | The assistant could not identify a reliable source for this rule. |

Check rule approval, verification of the number, and live access separately.

To check your first KPI, follow these steps.

1. Open **Details**. Match the identifier and rule version in both files.
2. In the guide, check which records and fields the rule uses.
3. If the source is **Partial** or **Unknown**, follow **Next check** before you rely on the result.
4. Under **How to test**, repeat the calculation with the sample inputs.
5. Compare your result with the expected result.
6. Under **When to update**, check when you will need fresh records.

If you need help, ask the assistant to explain 1 calculation using local test records.

Keep technical source details in the private guide and register. Exclude them from the dashboard file. Keep credentials and private paths out of every file.

In the [household inventory example](../examples/inventory-guide.md), 2 of 3 active items have photos. The log cannot confirm that the exported file is readable. The example uses fictional records and tests no cloud connection.

## Choose how people see the results

| Your goal | What to do |
| --- | --- |
| Check results yourself | Keep the file offline. Ask the assistant to [update it](DASHBOARD.md#update-the-dashboard) when you have new totals. You need no hosting account. |
| Share a fixed report privately | Put a dated copy behind the project's sign-in and access checks. Replace the copy when the totals change. |
| Show current results in your app | Build a dashboard screen in the app. The server checks access and returns the permitted totals at each update. |

Putting the file online does not connect it to your records. **Save a copy** downloads personal edits. It does not update the shared report.

<a id="what-does-the-helper-need"></a>

## Plan a change to your app

You can manage each step yourself if you have the required permissions. Use the findings in your guide to fill in the plan.

| Work | What to include | Permission to confirm |
| --- | --- | --- |
| Prepare the plan | Project, rule versions, audience, update schedule | Which files the assistant can read |
| Build and test | Test environment, data sources, access by role and account | Local changes and permitted test records |
| Release | Exact version, destination, release owner, previous working version | Separate authorization for that version and destination |

Approval of a KPI covers its definition only. Get separate permission for new tracking, paid resources, or access changes.

<a id="example-handoff-for-elm-bulletin"></a>

## Example of a live dashboard for Elm Bulletin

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

> Show me the proposed setting names and secret names for my test app. Explain what each change does. Leave the settings unchanged.

> Show me the dashboard version, test results, destination, and recovery plan. Wait for my release decision.

If you have the required permissions, you can authorize each operation separately in the same conversation. The assistant uses the project's approved tools. If it lacks access, it tells you which step remains and what permission it requires.

For Azure App Service, see [how the server reads a secret from Azure Key Vault](https://learn.microsoft.com/en-us/azure/app-service/app-service-key-vault-references).
