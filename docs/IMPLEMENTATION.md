# How your dashboard gets its numbers

[Web KPI System](../README.md) · [All guides](README.md) · [Dashboard setup](DASHBOARD.md) · [Help](HELP.md)

**Start with one number you can check yourself.** Pick a complete day and a report you trust. The assistant can help you find the records behind it.

For example, two of three items have a photo in a [fictional household inventory](../examples/inventory-guide.md). After a refresh, the dashboard should show **2 of 3 items (66.7%)**. If the photo list is unavailable, the result is **Unknown**.

| What you have | What it tells you |
| --- | --- |
| A sample dashboard | How the pages and charts will look. The sample uses fictional numbers. |
| A saved setup plan | Where you want to open the dashboard and which records you want to use. |
| A verified connection | The dashboard read the permitted records, refreshed and matched an independent check for the same period. |

[Choose your settings](#what-you-do) · [Check the result](#what-the-assistant-does) · [Find a source](#find-the-source-of-a-kpi)

## What you do

Open [your sample](DASHBOARD.md#make-the-sample-yours). Select **Save a copy** to keep your layout. You can stop here.

When you want current numbers, [ask AI to suggest a plan](LIVE-DASHBOARD.md) using your app, usual sign-in and reports. To fill in the plan yourself, select **Set up live data**.

| Setup question | An easy starting point |
| --- | --- |
| Where should your dashboard live? | Choose **My existing app** if you already have a private page there. Otherwise, choose **Help me decide**. |
| Who can see it? | Start with **Only me**. Review access before adding a team. |
| When should the numbers update? | Choose **When I open the dashboard** or **Once a day**. The assistant checks what the source supports. |
| Where do your numbers come from? | Pick the **Main source**. Use **Choose a different source for a KPI** for exceptions. |

For example, the dashboard can run on Vercel while orders come from Azure and errors come from activity logs. If you’re unsure, name the report you usually check. You can answer the same questions in chat.

1. Select **Review plan**. Open **Check each number** and review the source beside each one.
2. Select **Save setup plan**. Copy the request under **Build a live dashboard with AI** into chat. Tell the assistant where you saved the private `KPI-setup.json` file.
3. Review any open questions and the access needed. Approve each change you want.
4. If you need to sign in, use your regular sign-in screen. Keep passwords and access codes out of chat.

> Use my saved plan. Help me connect one number and check it against my report.

## What the assistant does

The assistant follows each chosen number from its original records to your dashboard. It confirms how to count it, what dates the records cover and who may see it.

After you authorize the connection, check one total together.

1. Open the dashboard with your usual account. Select **Refresh**.
2. Check the date of the latest update.
3. Compare the number with your report for the same account, period and filters.
4. If the totals differ, open **Details**. Ask the assistant to explain what each source counted.

For example, if the store’s payment report arrives late, the dashboard should flag that delay. A booking count from separate, complete records can still update.

**50% verified (1 of 2)** means one number passed its checks. The assistant identifies the other number and explains what’s missing. You decide separately whether to publish the tested changes.

## When the records change

> Update my dashboard. We changed where we save refunds.

The assistant checks which numbers use those records. At Birch Paper, that includes both **Item refunds** and **Net sales**. An independent count of **Paid orders** can keep its earlier check if the evidence still applies.

**100% reviewed** means the assistant finished looking at the change. Before relying on the affected totals, [check each one after a refresh](DASHBOARD.md#check-the-connection). You can also [try new suggestions](MAINTENANCE.md#try-a-suggestion) in the sample or [include this review in future page work](MAINTENANCE.md#check-every-page-change).

<a id="what-does-the-helper-need"></a>

## Find the source of a KPI

In an offline copy, open **Details** for a key performance indicator (KPI). If the assistant supplied a private `IMPLEMENTATION.md` guide, find the same number there. Check **Source status**.

| Source status | What it means |
| --- | --- |
| **Traced** | The guide identifies the records, fields, access method, and calculation. Test the connection separately. |
| **Partial** | The review found a possible source. A field or step is missing. |
| **Unknown** | The review could not identify a reliable source. |

**How to test** gives you a check. **When to update** explains when to get new records. A guide describes a connection. It cannot prove that a dashboard reads current records.

<details>
<summary>How updates and history work</summary>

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

Use the rules you chose to plan how each measure will receive new data.

- **Current setup** and **Past coverage** identify what you can calculate today and the first period with reliable records.
- **Proposed changes** and **Systems needed** describe the work required for ongoing updates. Check which changes you approved.
- **History to keep** gives the proposed or approved retention period. **Refresh schedule** tells you when the next update is due.
- **Who maintains it** names the person or team responsible for failed updates. **How to check it** explains how to verify the result.

Suppose you approve keeping 365 days of daily totals and collection starts on Monday. On Tuesday, the dashboard can show Monday's verified total. Earlier dates stay **Unknown** unless you have complete records for an independent count.

If the guide says **Unknown**, follow **Next check** to find the missing evidence. An older guide can list a source without an ongoing feed plan.

</details>

## Choose how people see the results

| Your goal | What to do |
| --- | --- |
| Read the results yourself | Keep the file on your computer. Ask for an [update](DASHBOARD.md#update-the-dashboard) when you have new totals. |
| Share a fixed report | Create a dated copy with only the data each reader may receive. Protect it with sign-in and access checks. |
| Show current results in your app | Ask for a dashboard screen. The server verifies who can read each total before it sends the result. |

A fixed report keeps the same results even if you put it online. A connected dashboard reads new totals from the approved records. Use **Save a copy** on the editable sample to keep personal edits on your computer.

Confirm that you may copy each file. Hidden numbers, suggestions and notes stay in the download. If you cannot export data, ask for a fictional example and a plan for a protected app screen.

<details>
<summary>Connection example and instructions for your developer</summary>

## Plan a change to your app

Tell the assistant which app, pages, rule versions, and users the plan covers. Name the records it may read and how often the results must update.

> Plan a live dashboard for my app. Show where each total comes from. Tell me which permissions I need.

A rule decision covers its definition. Approve local changes, new tracking, paid services, and access changes separately when they apply.

### Use the saved setup plan

Treat the file as preferences. Confirm every selected number against the approved rule and version for this account. Resolve new ideas and missing selections with the owner.

The dashboard host can differ from its sources. For example, a dashboard on Google Cloud could show orders from a private app and errors from logs. Use trusted server settings to identify each read.

See the [connection instructions](../skills/web-kpi-system/references/connected.md) for the server checks. A saved plan cannot grant access, create a daily update or publish a dashboard.

For a chart, use only the history this viewer may see. Check that the last point matches the current result and period. If history is missing or unreliable, show the checked total alone.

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

1. Compare the test screen with the agreed layout for this audience.
2. Check each total against an independent count after a refresh.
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

</details>

[Dashboard guide](DASHBOARD.md) · [Instructions for the assistant](../skills/web-kpi-system/references/hosting.md) · [All guides](README.md)
