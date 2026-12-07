# Maple Home inventory review

**The owner wants to check for missing photos and confirm that the export file is readable.**

This example shows the six phases for a household inventory app with [fictional records](snapshot.json). It covers June 2026 in Coordinated Universal Time (UTC). The June results exclude July 1 at 00:00 UTC and all later activity.

<a id="1-examine-what-the-app-already-counts"></a>

## 1. Define and audit

The household report shows 2 results. The example includes 4 sources.

| Source | What the check can establish |
| --- | --- |
| `report` | The reported item count and photo coverage at the June cutoff |
| `inventory` | Saved items, archive status, and photo links in a simulated Azure Cosmos DB for NoSQL container |
| `photos` | The complete list of stored photo objects for each household at the same cutoff |
| `requestLog` | Export events for each request, including retries |

The check covers all 4 supplied sources. It cannot confirm the original report code, screens, permissions, or cloud connections. There is no web activity history.

Open the [illustrated Phase 1 report](../../examples/inventory-findings.pdf) and [matching register](../../examples/inventory-register.md). They show the definitions selected for this fictional household, their sources, and the measurement gaps.

<a id="2-select-measures-by-category"></a>

### Select measures by category

A key performance indicator (KPI) helps the owner make a decision. In the fictional interview, the owner chose to define 2 existing measures and 1 new measure. The assistant presented each one separately.

| Category | Measure | Use in the draft |
| --- | --- | --- |
| Inventory | I1 · Active items | Compare the count with the existing report. Use it as the total for I2. |
| Data quality | I2 · Photo coverage | Compare the percentage with the existing report. Find items without a stored photo. |
| Reliability | I3 · Export success | Propose a check for readable exports. The report has no result for this measure. |

The report supplies totals only. The draft rules for I1 and I2 reproduce those totals. The original counting rules remain unknown.

All 3 active items have photo links. Only 2 have a matching object in the same household.

| Possible rule for I2 | June result | What the owner learns |
| --- | ---: | --- |
| Count an item with any photo link. | 3 of 3 · 100% | Every active item has a link. |
| Require a link to a stored photo in the same household. | 2 of 3 · 66.7% | The owner needs to check 1 item. |

For I2 the assistant first asks, **Do you want to define this KPI?** The owner chooses **Yes**. It explains the two counts before asking which rule to use. The fictional owner selects the stored photo rule. Image quality remains unknown. The rule covers the active items in this household at the June cutoff.

Report P1.3 contains all three completed definitions and no excluded recommendations. It awaits the owner's explicit approval. The following phases illustrate what could happen afterward.

<a id="3-compare-the-rules"></a>

## 2. Review and approve

After the owner approves report P1.3, carry its definitions into Phase 2. Use the existing count, audience, and page decisions for I2. Ask which selected change the owner wants to take forward. In this example, implementation decisions for all 3 KPIs remain **Pending**.

## 3. Implement the approved change

For a real implementation, first confirm the affected page and the approved rule version. The following prompt illustrates a local change for I2. This draft case has no implementation approval.

> On the approved owner’s inventory summary, show the percentage of active items with a stored photo in the same household.
>
> Calculate each item once on the server. Use the verified household scope and one cutoff for inventory and storage. If the storage list is incomplete, show Unknown.
>
> Check the display against 2 of 3 active items. Keep photo keys and source records private.

<a id="4-check-the-results"></a>

## 4. Validate and check for bugs

| Measure | Result | Reason |
| --- | --- | --- |
| Active items | 3 | The saved inventory lists 4 items. The owner archived 1. |
| Photo coverage | 66.7% | 2 of 3 active items have a linked photo in household storage. |
| Export success | Unknown · Unverified | The log shows a submission, a retry, and a success message for 1 request. It cannot prove file readability. |

Count a repeated photo link once. Ignore a stored photo with no link. Another household's photo cannot qualify.

A complete storage list can confirm that a linked photo is missing. If the list is incomplete, coverage remains **Unknown**.

### Findings review

- **Open** · Check for accepted export jobs and readable files. Request events alone cannot establish the success rate.
- **Open** · The owner needs to check the missing photo. The same object name in another household cannot satisfy the rule.
- **Needs validation** · The report owner needs to confirm the original rules before anyone compares periods. Only 1 period is available.

## 5. Release for user testing

This example supplies data files only. No app release was requested or tested.

For a project release, identify the approved version and user-test environment. Give the owner a test using the authorized household account. Expect 3 active items, 66.7% photo coverage, and unknown export success for this packet.

Record the owner’s actual result and any issues. A successful deployment alone cannot confirm user acceptance.

<a id="5-build-and-try-the-dashboard"></a>

## 6. Offer a sample dashboard

If the owner chooses a sample, the suggested name is **Inventory check**. The draft uses **Numbers** because June is the only available period. The household owner receives a private offline file and a separate guide.

1. In the extracted repository, open `examples/inventory.html` in your browser.
2. Select **Details** for each result.
3. Read the [example implementation guide](../../examples/inventory-guide.md) to see which sources support each result.
4. Select **Edit dashboard** to change the title or layout.
5. Select **Apply changes**.
6. Select **Save a copy**.

## Plan live updates for this example

This plan is **Prepared only**. No cloud connection, secret, or release is part of the example.

1. Ask the assistant to locate the server operation that checks household membership.
2. Match the example fields to the app's actual container, storage list, and export records.
3. Identify the minimum server read permissions for each source. Keep setting names and secret references in the private plan.
4. For I1, read the complete household inventory at the cutoff. Exclude archived items.
5. For I2, compare each photo link with the same household's storage list at that cutoff.
6. For I3, match each accepted job to its output and proof of readability. Keep the rate unknown until both counts are reliable.
7. Send only permitted totals and their status to the protected app screen. Include the last successful update time.
8. Test a missing storage list. I1 must still show 3. I2 must show **Unknown**.
9. Test another household with the same item and photo identifiers. The Maple Home results must stay unchanged.

Ask the owner how often to refresh the results. A monthly chart needs a complete record of each month. Check access and the [release plan](../../docs/IMPLEMENTATION.md#test-and-release) before anyone changes the app.

## Repeat the local check

From the repository root, run this command with Python 3.

```text
python -B tests/inventory/test_inventory.py
```

The test recalculates the results and compares both example files. It also checks household isolation and missing records.
