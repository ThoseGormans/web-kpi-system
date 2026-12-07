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

Check the household and archive filters in the report calculation. A count cannot show whether the owner recorded every item.

## T2 · Data quality

| Identifier and rule version | Current measure | Action | Report field | Verification | Approval |
| --- | --- | --- | --- | --- | --- |
| I2 · Unknown | Photo coverage | Find items that need a photo | E1 · `photoCoverage` | Match for 66.7% | Unknown |

All 3 active items in E2 have links. Only 2 have matching photo objects in E3 for the same household. Rounded to 1 decimal place, **2 ÷ 3 × 100 = 66.7%**.

Count each item once, even with a repeated link. Exclude unlinked objects and archived items. A photo in another household cannot satisfy a link.

**Source status · Partial.** The original formula is unknown. An incomplete storage list would leave this check unverified.

Check the missing photo. Confirm whether the report checks storage or only counts links.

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
| Category | Inventory |
| Audit result | Existing label. The report shows 3. Its original rule is unknown. |
| Definition | Count each saved item in this household once just before the cutoff. Exclude archived items. |
| Page and reader | Proposed household overview for the signed-in owner. Confirm the route and its access check. |
| Source | E2 has saved items, household scope, item key, archive state, and cutoff. E1 gives a comparison total. |
| Implementation | Derive the household on the server. Read its complete inventory snapshot. Count distinct active items and display the count and cutoff. |
| Validation | E2 has 4 household items including 1 archived item. Expect 3. A matching item key in another household must have no effect. |
| Owner action | Check whether the inventory includes every item the owner still owns. |

**Draft phase 3 prompt**

> Use the attached Maple Home register, version P1.2 (`inventory-register.md`). Read I1 version 1 and its phase 2 implementation approval. Ask for the entry or approval record if either is missing.
>
> Implement I1 version 1 on the private household overview. Verify the page and server access check in the app. Apply the household scope, June cutoff, and archive exclusion from the register.
>
> Expect 3 active items. Exclude the archived item and records from another household.

### 2. I2 · Photo coverage

| Field | Proposed rule version 1 |
| --- | --- |
| Category | Data quality |
| Audit result | Existing label. The report shows 66.7%. Its original rule is unknown. |
| Definition | Divide active items with a linked photo in household storage by all active items at the same cutoff. Multiply by 100. Round to 1 decimal place, with ties rounded up. |
| Page and reader | Proposed household overview for the owner. The item detail page can show which link needs review. |
| Source | E2 holds active items and photo links. E3 lists stored objects for the same household and cutoff. |
| Implementation | Match links to the complete household storage list on the server. Count each covered item once. Show the percentage and both counts. |
| Validation | Expect 2 of 3 or 66.7%. Repeated links and other households cannot raise coverage. With no storage list, expect Unknown. |
| Owner action | Inspect the item with a missing stored photo. |

**Draft phase 3 prompt**

> Use the attached Maple Home register, version P1.2 (`inventory-register.md`). Read I2 version 1 and its phase 2 implementation approval. Ask for the entry or approval record if either is missing.
>
> Implement I2 version 1 on the private household overview. Verify the page and server access check in the app. Match active inventory items with stored household photos at the same June cutoff.
>
> Use the versioned rule and rounding. Expect 66.7% from 2 of 3 items. Test repeated links, missing lists, and a second household.

### 3. I3 · Export success

| Field | Proposed rule version 1 |
| --- | --- |
| Category | Reliability |
| Audit result | Data missing. E4 shows a submitted request, retry, and success entry. Job acceptance and output readability remain unknown. |
| Definition | Count each household export accepted in June once. Show the percentage with a completed, readable file before the cutoff. |
| Page and reader | Proposed owner export history. Verify the actual page and the export service before implementation. |
| Source | Find accepted jobs, completed outputs, and successful read checks. Link by household and request. E4 supplies only request events. |
| Implementation | After approval, record missing job or read outcomes. Return an owner-scoped rate only when the accepted and readable counts are complete. |
| Validation | E4 alone must show Unknown. With 2 accepted requests and 1 readable file, expect 50%. Exclude the July 1 request. |
| Owner action | Check the failed job or inaccessible file before the owner relies on the export. |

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
