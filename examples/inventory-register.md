# Maple Home · Phase 1 register

[Illustrated report](inventory-findings.pdf) · [All 5 phases](../tests/inventory/review.md)

**The household report shows 3 active items and 66.7% photo coverage.** Both values match independent calculations. A success message cannot confirm that the owner can read the export.

This initial register lists 2 existing key performance indicators (KPIs). **P1.1** identifies the review version. The original rules and their versions are **Unknown**.

The source status here applies to the original report rules. Later phases check the sources for each draft rule separately.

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

## Continue when ready

> Continue to phase 2 from the Maple Home register, version P1.1. Use the same household and June 2026 cutoff. Suggest what to track first and explain why.
