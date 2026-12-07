# How to use your implementation guide

[Overview](../README.md) · [Dashboard guide](DASHBOARD.md) · [Instructions for the assistant](../skills/web-kpi-system/references/hosting.md)

Start with 1 number on your dashboard. Can you get the same number from your records?

In Phase 6, you can ask for 2 private files. Open `KPI-dashboard.html` in your browser. Use `IMPLEMENTATION.md` to find the records for each number.

If you need help choosing what to measure, [start your first review](BEGINNERS-GUIDE.md#start-the-guided-review).

## Find the source of a KPI

1. Open **Details** for 1 key performance indicator (KPI).
2. Find the same measure and rule version in your guide.
3. Read **Source status** to see which records you can use.
4. If a field or source is missing, follow **Next check**.
5. Under **How to test**, calculate the result from the sample records.
6. Compare your result with the expected result.

| Source status | What it means |
| --- | --- |
| **Traced** | The guide identifies the records, fields, access method, and calculation. Test the connection separately. |
| **Partial** | The review found a possible source. A field or step is missing. |
| **Unknown** | The review could not identify a reliable source. |

The item and photo lists show that 2 of 3 active items have photos (66.7%). A log entry alone cannot show whether an exported file opens. [Fictional inventory guide](../examples/inventory-guide.md)

**When to update** tells you when to get new records. The guide uses the sources from the [Phase 1 findings](BEGINNERS-GUIDE.md#read-your-phase-1-findings). Keep technical source details in the private guide and register.

### Data Source & Implementation Assessment

For each KPI with a new assessment, check its source, calculation, and collection method before building the dashboard.

| In your private guide | What to look for |
| --- | --- |
| **Collection method** | Which job, report, or export collects the records and when it runs. |
| **Result storage** | Where each total is kept, which dates are available, and when the last update succeeded. |
| **Dashboard access** | How each reader gets only the totals for their permitted account, role, and dates. |

If a daily import stops halfway, its checkpoint tells you which batch the job last saved. Keep a separate checkpoint for each source. When you retry, update the same daily totals so the batch counts once.

If several KPIs need the same history, the app can store their permitted summaries together. A shared application programming interface (API) on the server can check each reader's access. It returns the totals that reader may see, with their status and cutoffs.

If a payment update is overdue, mark the affected result **Late data**. Keep a verified booking count that uses an independent source. Use **Unknown** when evidence for a count is missing.

## Find out when a dashboard can show history

If Phase 1 includes a feed plan, your private guide shows how each selected measure can receive new data.

- **Current setup** and **Past coverage** identify what you can calculate today and the first period with reliable records.
- **Proposed changes** and **Systems needed** describe the work required for ongoing updates. Check which changes you approved.
- **History to keep** gives the proposed or approved retention period. **Refresh schedule** tells you when the next update is due.
- **Who maintains it** names the person or team responsible for failed updates. **How to check it** explains how to verify the result.

Suppose you approve keeping 365 days of daily totals and collection starts on Monday. On Tuesday, the dashboard can show Monday's verified total. Earlier dates stay **Unknown** unless you have complete records for an independent count.

If the guide says **Unknown**, follow **Next check** to find the missing evidence. An older guide can list a source without an ongoing feed plan.

## Add the approved KPI to an app page

| Phase | What you do |
| --- | --- |
| 1 · Define and audit | Define each selected KPI. Check the rule, page, and permitted users. Approve the final report version. |
| 2 · Review | Use those answers to choose which changes to make. Specify which edits the assistant can make locally. |
| 3 · Implement | Ask the assistant to apply the approved change on that page. |
| 4 · Validate | Compare the result with an independent count. Test access. Fix and retest confirmed problems. |
| 5 · User test | Authorize the version and test environment. Try the agreed user account after release. Record your decision. |
| 6 · Dashboard | Choose whether you want a sample dashboard. You can also request one directly from a saved review. |

## Choose how people see the results

| Your goal | What to do |
| --- | --- |
| Read the results yourself | Keep the file on your computer. Ask for an [update](DASHBOARD.md#update-the-dashboard) when you have new totals. |
| Share a fixed report | Create a dated copy with only the data each reader may receive. Protect it with sign-in and access checks. |
| Show current results in your app | Ask for a dashboard screen. The server verifies who can read each total before it sends the result. |

An online copy still shows fixed results. **Save a copy** saves personal edits to your computer.

Confirm that you may copy each file. A hidden measure stays in the file. If you cannot export the data, ask for a fictional example and a plan for a protected app screen.

<a id="what-does-the-helper-need"></a>

## Plan a change to your app

Tell the assistant which app, pages, rule versions, and users the plan covers. Name the records it may read and how often the results must update.

> Plan a live dashboard for my app. Show where each total comes from. Tell me which permissions I need.

A rule decision covers its definition. Approve local changes, new tracking, paid services, and access changes separately when they apply.

<a id="example-handoff-for-elm-bulletin"></a>

## Example of a live dashboard for Elm Bulletin

Elm Bulletin links each refund to its payment. The server links each payment to a subscription or an ad. [Fictional service dashboard](CHART-EXAMPLES.md)

| Measure | How the server calculates it | Expected result for June 2026 |
| --- | --- | ---: |
| P1 · Subscription fees collected | Add settled subscription fees. Subtract confirmed subscription refunds. | 1200 USD |
| P2 · Ad payments received | Add settled ad payments. Subtract confirmed ad refunds. | 350 USD |
| P3 · Paying subscriptions | Count each subscription once if the service kept some or all of a fee settled that month. | 120 subscriptions |

USD means US dollars. Use Coordinated Universal Time (UTC) for the reporting month. Use the settlement month for payments and the confirmation month for refunds.

Exclude tax and unpaid amounts. Use amounts before costs. At the June cutoff, 123 subscriptions had paid and 3 had received full refunds.

The 3 rules still need an owner decision. A release needs separate approval.

## Protect access and secrets

Verify the user's role and account for every request, including direct file links. Return only permitted totals, units, periods, and the data cutoff. Show **Unknown** when data is missing.

Keep individual records on the server. Keep private reports out of public storage and shared caches. A reader can keep a downloaded copy.

Your server can read a setting from an environment variable. For example, `KPI_TIME_ZONE` can hold `UTC`. Use the setting names from your app.

If a connection needs a secret, store it in Azure Key Vault or another protected store. A server setting such as `KPI_DATA_SECRET_REF` can identify the secret. [Azure Key Vault references](https://learn.microsoft.com/en-us/azure/app-service/app-service-key-vault-references)

Give the server identity only the access it needs. Keep passwords and access keys out of browser code, dashboard files, logs, and chat.

## Test and release

1. Compare the test screen with the offline example.
2. Compare the totals with an independent count.
3. Test access without sign-in, with the wrong role, and from another account.
4. Record how to restore the previous version or disable the new dashboard.
5. After the checks pass, ask the owner to authorize the exact version and destination.
6. Use the project's release tools for that version and destination.
7. Verify the deployed version, access, totals, and cutoff.
8. If a release check fails, follow the recovery plan.
9. Record the active version, destination, results, open issues, and next action.

## Requests you can copy

> Show me the server settings and secret names my test app needs. Explain what each setting does.

> Show me the version, destination, test results, and recovery plan. Wait for my release decision.

Give separate permission to connect a source, change a secret, or publish a dashboard. If the assistant lacks access, it tells you which step still needs permission.
