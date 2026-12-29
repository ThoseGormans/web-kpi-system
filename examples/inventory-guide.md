# Private dashboard guide

**Open your offline copy in a browser.** Pick one number and select **Details** to see how it was counted.

## Phase 7 · Continual KPI monitoring

Ask your assistant, “Check for new KPIs whenever we change a page.” During that work, the assistant checks what the app records. In the updated copy, open the page you want. Select **Add KPI → New suggestions**. Select **Add** to place a widget on that page. To check your existing numbers, ask **Check my dashboard**.

## Optional · Build a live dashboard with AI

Say “Help me build a live dashboard using my current setup.” Your assistant can check your existing app, sign-in and reports. It can ask for missing details one at a time and show you a plan. You choose whether to connect your records.

Keep this guide, your dashboard and any setup plan private. The dashboard file includes hidden numbers and suggestions. Use the sign-in screen for your service. Keep passwords out of chat.

~~~text
Dashboard  Inventory check
Role  Household owner
Scope  Maple Home
Period  Jun 2026
Cutoff  July 1, 2026 at 00:00 UTC
Display  Numbers
~~~

This example uses fictional data. Use it for practice.

Select **Add page** to group related numbers together.

For a new number, select **Add KPI**. Select **Create a KPI**. Describe what you want to count.

## Compare a result with your records

1. Select **Details** for 1 measure in the dashboard.
2. Find the same measure and rule version below.
3. If you have the records, repeat the calculation for the same period and group.
4. Compare your result with the original result in **Details**.
5. If records are missing or the results differ, follow **Next check**.

## Measures

**Pending** means the owner still needs to choose a rule. **Check** applies to the original result. If you enter a different value, it stays **Unverified**.

**Source status** tells you what the review found.

- **Traced** means the guide identifies the records, fields, access method, and calculation. Test the connection separately.
- **Partial** means the review found a possible source. A field or step is missing.
- **Unknown** means the source is unclear.

~~~text
Measure  Active items
Rule  Count each saved item in this household once just before the cutoff. Exclude
    | archived items.
Unit  items
Period  Jun 2026
Result status  Available
Check  Match
Approval  Pending
Source status  Traced
How to test  Expect 3 active items. Exclude the archived item and the other household.
Next check  Before you use real records, confirm the container, partition key, and
    | rule for archived items.
Evidence  See inventory and report.activeItems in tests/inventory/snapshot.json.
Records and fields  inventory represents an Azure Cosmos DB for NoSQL container. Its
    | partition key is /household.
Calculation  Count distinct id values in the household partition where archived is
    | false.
Read access  On the server, verify which household the user belongs to. Read only that
    | household's partition.
When to update  At month end, use the full list saved for the cutoff. If the list is
    | incomplete, show Unknown.
Identifier  I1
Version  1
Category  Inventory
Visibility  Shown
Page  Overview
~~~

~~~text
Measure  Photo coverage
Rule  Divide active items with a linked photo in household storage by all active items
    | at the same cutoff. Multiply by 100. Round to 1 decimal place, with ties rounded
    | up.
Unit  %
Period  Jun 2026
Result status  Available
Check  Match
Approval  Pending
Source status  Traced
How to test  Expect 2 of 3 items, or 66.7%. A repeated link counts once. A match in
    | another household cannot qualify.
Next check  Confirm that the storage list includes all objects for the household at
    | the cutoff.
Evidence  See inventory, photos, and report.photoCoverage in
    | tests/inventory/snapshot.json.
Records and fields  Match inventory.rows.photoRefs to photos.rows.object for the same
    | household. The photos list shows which files exist in storage.
Calculation  Count each active item with a matching link once. Divide by I1 and
    | multiply by 100. If I1 is 0, show No eligible records.
Read access  Read only the signed-in user's permitted household records and file list.
    | The check needs no image contents.
When to update  Use complete lists with the same asOf cutoff. If the file list is
    | missing, show Unknown.
Identifier  I2
Version  1
Category  Data quality
Visibility  Shown
Page  Overview
~~~

~~~text
Measure  Export success
Rule  Count each household export accepted in June once. Show the percentage with a
    | completed, readable file before the cutoff.
Unit  %
Period  Jun 2026
Result status  Unknown
Check  Unverified
Approval  Pending
Source status  Partial
How to test  Expect Unknown and Unverified even when the log says success. A second
    | attempt cannot prove the file opens.
Next check  Identify the accepted job record and a successful file read for the same
    | household and request.
Evidence  See requestLog in tests/inventory/snapshot.json. Job and file records are
    | missing.
Records and fields  requestLog uses household, request, time, and event. Group retries
    | by household and request.
Calculation  Divide accepted requests with a readable file by all accepted requests.
    | Multiply by 100. The log alone cannot give either count.
Read access  Use only this household's log. Request matching job and file checks
    | through an authorized server.
When to update  Include June 1 at midnight UTC. Exclude July 1 at midnight UTC.
    | Recheck when job and file evidence arrives.
Identifier  I3
Version  1
Category  Reliability
Visibility  Shown
Page  Overview
~~~

## Save an offline copy

1. Select **Edit dashboard**.
2. Select **Edit** beside a number to change it. Clear its checkbox to hide it.
3. Select **Apply changes**.
4. Select **Save a copy**.
5. Open the download to see your edits.

The file shows fixed results. Ask the assistant to update it when you have new totals.

## Share a report or show live results

For a **private report**, name who can read each measure. Ask for a copy with only their permitted data. Protect that copy with sign-in and access checks.

To prepare a plan for **live results**, select **Set up live data**. Choose where to host the dashboard. Choose where each number comes from.

Select **Save setup plan**. Keep **KPI-setup.json** private. The download shows a message you can copy into your chat. After approval, check one refreshed total against your report before connecting the rest.

1. Confirm the rule version and update time for each measure.
2. List the server settings and read permissions for the chosen environment.
3. After you authorize the connection, verify the user's role and account on the server before each read.
4. Send only the permitted totals, their status, and the time of the last successful update.
5. Test with local records from 2 accounts.
6. Test the display for a failed read (**Unknown**) and a late update (**Late data**).

If the connection needs a secret, give the server access through a protected store such as Azure Key Vault. Keep the secret out of the browser, files, and chat.

**Before release**, test access and totals for the exact version and environment. Record how to restore the previous version. Get separate approval to publish, connect a source, or change a secret.
