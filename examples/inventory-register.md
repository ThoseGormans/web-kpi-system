# Maple Home · Phase 1 register

[Illustrated report](inventory-findings.pdf) · [All 6 phases](../tests/inventory/review.md)

**The household report shows 3 active items and 66.7% photo coverage.** Both values match independent calculations. A success message cannot confirm that the owner can read the export.

This initial register lists 2 existing key performance indicators (KPIs). **P1.2** identifies the review version. The original rules and their versions are **Unknown**.

The source status here applies to the original report rules. Later phases check the sources for each draft rule separately.

**Application type** · Household inventory. The supplied packet supports this classification. Confirm the intended pages with the owner in phase 2.

## Scope and evidence

The review covers 3 of 3 tasks and 4 of 4 sources in the [fictional June 2026 packet](../tests/inventory/snapshot.json). The reader is the Maple Home owner. Include only this household’s results, even when another household uses the same identifiers.

The period starts on June 1 at 00:00 Coordinated Universal Time (UTC). Exclude July 1 at 00:00 UTC and later activity. The item and storage lists show the state just before that cutoff.

| Evidence | Source | What it shows |
| --- | --- | --- |
| E1 | `report` | The household, cutoff, and 2 reported totals |
| E2 | `inventory` | Complete saved item list, archive status, and photo links |
| E3 | `photos` | Complete list of stored photo objects at the same cutoff |
| E4 | `requestLog` | Export events with a household, request identifier, and time |

The diagrams describe tasks from the records. **Link unverified** means the records cannot confirm how 1 step led to the next.

We could not check screens, web activity, app code, access controls, or cloud connections. The app version, refresh schedule, prior results, and targets are unknown. The evidence identifies no owner approvals.

## T1 · Inventory

| Identifier and rule version | Current measure | Action | Report field | Verification | Approval |
| --- | --- | --- | --- | --- | --- |
| I1 · Unknown | Active items | Check the saved inventory | E1 · `activeItems` | Match for 3 items | Unknown |

E2 lists 4 distinct item identifiers in the household. Exclude the 1 archived item. The remaining 3 match E1.

**Source status · Partial.** The records support this calculation. The original report filters remain unknown.

Find how the report selects the household and excludes archived items. A count cannot show whether the owner recorded every item.

## T2 · Data quality

| Identifier and rule version | Current measure | Action | Report field | Verification | Approval |
| --- | --- | --- | --- | --- | --- |
| I2 · Unknown | Photo coverage | Find items that need a photo | E1 · `photoCoverage` | Match for 66.7% | Unknown |

All 3 active items in E2 have links. Only 2 have matching photo objects in E3 for the same household. Rounded to 1 decimal place, **2 ÷ 3 × 100 = 66.7%**.

Count each item once, even with a repeated link. Exclude unlinked objects and archived items. A photo in another household cannot satisfy a link.

**Source status · Partial.** The original formula is unknown. An incomplete storage list would leave this check unverified.

Find the missing photo. See if the report uses stored photos or only counts links.

## T3 · Export evidence

E4 shows 3 June events for 1 request. They record a submission, a retry, and a success message. Exclude the July 1 submission and all other households.

E1 has no export measure. Use elsewhere is unknown. No accepted job, completed file, or read check appears in the packet.

## Findings review

- **Open** · The owner cannot rely on the export yet. Find the matching accepted job and confirm that the owner can read its completed file.
- **Open** · 1 active item has no matching stored photo. Inspect its link within Maple Home.
- **Needs validation** · The totals alone cannot confirm either original rule. Check the report calculation before comparing periods.

## Recommended KPIs in priority order

Each definition is a proposal for phase 2. The owner has not approved these changes.

### 1. I1 · Active items

| Field | Proposed rule version 1 |
| --- | --- |
| What it measures | Count each saved item in this household once just before the cutoff. Exclude archived items. |
| How to use it | Compare this count with the items the owner still owns. |
| What we found | The report shows 3 active items. Its counting rule is unknown. |
| Category | Inventory |
| Where to show it | Proposed page for the owner. Find the household overview and see who can open it. |
| Where to get data | E2 lists the household, item identifier, archive state, and cutoff for each saved item. Compare the total with E1. |
| What to change | On the server, identify the owner's household. Read all its saved items at the cutoff. Count each active item once and show the count and cutoff. |
| How to test it | E2 has 4 items. Exclude 1 archived item and expect 3. Ignore a matching item identifier from another household. |

**Draft phase 3 prompt**

> Use the attached Maple Home register, version P1.2 (`inventory-register.md`). Read I1 version 1 and its phase 2 implementation approval. Ask for the entry or approval record if either is missing.
>
> Implement I1 version 1 on the private household overview. Verify the page and server access check in the app. Apply the household scope, June cutoff, and archive exclusion from the register.
>
> Expect 3 active items. Exclude the archived item and records from another household.

### 2. I2 · Photo coverage

| Field | Proposed rule version 1 |
| --- | --- |
| What it measures | Divide active items with a linked photo in household storage by all active items at the same cutoff. Multiply by 100. Round to 1 decimal place, with ties rounded up. |
| How to use it | Find the item that has no stored photo. |
| What we found | The report shows 66.7% photo coverage. Its counting rule is unknown. |
| Category | Data quality |
| Where to show it | Proposed page for the owner. Show the rate on the household overview. Identify the missing photo on the item detail page. |
| Where to get data | E2 lists active items and photo links. E3 lists all stored photos for this household at the same cutoff. |
| What to change | On the server, match each item's links to stored photos for this household. Count each matched item once. Show the percentage and both counts. |
| How to test it | Expect 2 of 3, or 66.7%. Ignore repeated links and photos in other households. If the storage list is missing, show Unknown. |

**Draft phase 3 prompt**

> Use the attached Maple Home register, version P1.2 (`inventory-register.md`). Read I2 version 1 and its phase 2 implementation approval. Ask for the entry or approval record if either is missing.
>
> Implement I2 version 1 on the private household overview. Verify the page and server access check in the app. Match active inventory items with stored household photos at the same June cutoff.
>
> Use the versioned rule and rounding. Expect 66.7% from 2 of 3 items. Test repeated links, missing lists, and a second household.

### 3. I3 · Export success

| Field | Proposed rule version 1 |
| --- | --- |
| What it measures | Count each household export accepted in June once. Show the percentage with a completed, readable file before the cutoff. |
| How to use it | Examine any failed job or file that the owner cannot open. |
| What we found | Missing data. E4 shows a request, a retry, and a success message. We found no accepted job or readable file. |
| Category | Reliability |
| Where to show it | Proposed page for the owner. Find the export history and the service that creates the file. |
| Where to get data | E4 lists requests. Match each request to an accepted job, its output file, and a successful read. Use the same household for each match. |
| What to change | With approval, record whether each job finished and the owner could open its file. Show the rate only for this household when both counts are complete. |
| How to test it | With only E4, show Unknown. With 2 accepted requests and 1 readable file, expect 50%. Exclude the July 1 request. |

**Draft phase 3 prompt**

> Use the attached Maple Home register, version P1.2 (`inventory-register.md`). Read I3 version 1 and its phase 2 implementation approval. Ask for the entry or approval record if either is missing.
>
> Implement I3 version 1 on the private owner export history. Verify the page and server access check in the app. Link accepted jobs to completed, readable files for this household before the cutoff.
>
> Use both counts from the registered rule. E4 alone gives Unknown.
>
> With 2 accepted requests and 1 readable file, expect 50%. Exclude the July 1 request.

## Continue when ready

> Review the Maple Home recommendations from version P1.2 in phase 2. Show me 1 rule and its page at a time.
