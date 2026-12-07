# Private dashboard guide

This optional dashboard is an offline snapshot. Open it in your browser to view or edit the selected KPIs.

For a Phase 6 sample, start with the Phase 1 register. Use the selected rule versions and the latest implementation and validation results. A sample can include pending rules when you request a draft.

Keep both files in a private folder. The dashboard includes hidden measures and their history.

~~~text
Dashboard  Inventory check
Role  Household owner
Scope  Maple Home
Period  Jun 2026
Cutoff  July 1, 2026 at 00:00 UTC
Display  Numbers
~~~

This dashboard uses fictional data. Do not use it for business decisions.

## Check your dashboard

1. Open the dashboard file in your browser.
2. Select **Details** for each measure.
3. Check the original result with an independent calculation for the same period and scope.
4. If evidence is missing, follow **Next check** below. Resolve differences before you rely on a result.
5. If you own the decision, review each pending rule. Otherwise, ask the owner to review it.

## Measures

The check applies to the original result. Any number you enter remains unverified. This guide describes the initial dashboard.

**Traced** means the evidence identifies the records, fields, read method, and calculation. It does not confirm a working connection.

**Partial** means part of the plan is incomplete. **Unknown** means the source is unclear. Share this guide only with people who may see the source details.

~~~text
Measure  Active items
Identifier  I1
Version  1
Category  Inventory
Unit  items
Period  Jun 2026
Visibility  Shown
Approval  Pending
Check  Match
Result  Available
Rule  Count each saved item in this household once just before the cutoff. Exclude
    | archived items.
Source status  Traced
Evidence  See inventory and report.activeItems in tests/inventory/snapshot.json.
Records and fields  inventory represents an Azure Cosmos DB for NoSQL container. Its
    | partition key is /household.
Calculation  Count distinct id values in the household partition where archived is
    | false.
Read access  On the server, derive the household from verified membership. Read only
    | that partition.
When to update  At month end, use the complete snapshot for the cutoff. Otherwise show
    | Unknown.
How to test  Expect 3 active items. Exclude the archived item and the other household.
Next check  Confirm the container, partition key, and archive rule before you use real
    | records.
~~~

~~~text
Measure  Photo coverage
Identifier  I2
Version  1
Category  Data quality
Unit  %
Period  Jun 2026
Visibility  Shown
Approval  Pending
Check  Match
Result  Available
Rule  Divide active items with a linked photo in household storage by all active items
    | at the same cutoff. Multiply by 100. Round to 1 decimal place, with ties rounded
    | up.
Source status  Traced
Evidence  See inventory, photos, and report.photoCoverage in
    | tests/inventory/snapshot.json.
Records and fields  Match inventory.rows.photoRefs to photos.rows.object within the
    | same household. photos lists confirmed objects in storage.
Calculation  Count each active item with a matching link once. Divide by I1 and
    | multiply by 100. If I1 is 0, show No eligible records.
Read access  Use the authorized inventory partition and its household storage
    | manifest. Do not read image contents.
When to update  Require complete lists with the same asOf cutoff. A missing manifest
    | makes coverage Unknown.
How to test  Expect 2 of 3 items, or 66.7%. A repeated link counts once. A match in
    | another household cannot qualify.
Next check  Confirm that the storage list includes all objects for the household at
    | the cutoff.
~~~

~~~text
Measure  Export success
Identifier  I3
Version  1
Category  Reliability
Unit  %
Period  Jun 2026
Visibility  Shown
Approval  Pending
Check  Unverified
Result  Unknown
Rule  Count each household export accepted in June once. Show the percentage with a
    | completed, readable file before the cutoff.
Source status  Partial
Evidence  See requestLog in tests/inventory/snapshot.json. The packet has no job or
    | file records.
Records and fields  requestLog uses household, request, time, and event. Group retries
    | by household and request.
Calculation  Divide accepted requests with confirmed readable output by all accepted
    | requests. Multiply by 100. The log cannot establish either count.
Read access  Use only this household's log. Request matching job and file checks
    | through an authorized server.
When to update  Include June 1 at midnight UTC. Exclude July 1 at midnight UTC.
    | Recheck when job and file evidence arrives.
How to test  Expect Unknown and Unverified even with a success entry. A retry cannot
    | prove completion.
Next check  Identify the accepted job record and a successful file read for the same
    | household and request.
~~~

## Choose how to use the dashboard

### Keep an offline copy

Choose **Edit dashboard** to change the display. Select **Apply changes**. Select **Save a copy** to keep your edits.

Open the download to check your edits. Ask the assistant to refresh the dashboard when you have new totals.

### Request a private website

Ask the assistant to plan how to protect the report with sign-in. Specify who can see each measure. Exclude restricted data from each copy before delivery.

### Request automatic updates

Use the source checks above to plan a connection for each KPI. Link each server read to the corresponding app page and rule version. Keep the offline file separate.

1. Confirm the rule, data source, and update schedule for each measure.
2. List the read permissions and server settings needed for the selected environment.
3. After authorization, use the server to check each user's role and account before each read.
4. Return only the permitted totals, their status, and the time of the last successful update.
5. Test each calculation with local records, including a missing source and a second account.
6. Decide how you will check late or failed updates. Never show zero for a failed read.

Use server settings for the connection. If it needs a secret, use a protected store such as Azure Key Vault. The browser must never receive that secret.

### Before release

Name the exact app and environment. Agree on how to restore the earlier version if a check fails.

Before release, test access and compare the results with an independent calculation. Publishing, connecting a source, and storing or changing secrets each require separate approval. Keep passwords and access keys out of files and chat.
