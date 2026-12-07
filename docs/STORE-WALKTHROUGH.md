# Which numbers should an online store track?

**Start with the store owner's questions.**

> Which carts need attention? How many orders did we receive? How many customers were active in the last 30 days?

This fictional store has a public cart and checkout. Its private pages are Carts, Orders, and Customers. The owner may see totals for this store.

## Phase 1 · Define and audit

The assistant starts with **What type of app did you build, and what do people use it to do?** Here, the owner already identified an online store. The assistant can use that answer immediately.

The fictional order summary counts successful payment messages. The cart page shows individual carts. The customer page lists enabled accounts.

The owner wants high-level key performance indicators (KPIs) on the 3 private pages. This register and all proposed rules use version 1. The example uses Coordinated Universal Time (UTC).

| ID and category | KPI and definition | Owner page and action |
| --- | --- | --- |
| C1 · Cart activity | **Open carts.** Count distinct open, nonempty carts at the cutoff. Exclude ordered, expired, and deleted carts. | Carts · Check the current workload. |
| C2 · Cart activity | **Idle carts.** Among C1, count carts with no shopper change for at least 24 hours at the cutoff. | Carts · Investigate a possible checkout delay. |
| C3 · Cart activity | **Median open cart age.** For C1, find the median hours from creation to cutoff. | Carts · Compare the age of the open carts across days. |
| O1 · Orders | **Paid orders.** Count distinct orders first paid during the selected UTC day. | Orders · Plan fulfillment using the order total. |
| U1 · Customer activity | **Active customers.** Count distinct eligible accounts with a saved cart edit or paid order in the last 30 days. | Customers · Review recent purchasing activity. |
| U2 · Customer activity | **Inactive customers.** Count eligible accounts with neither qualifying action in the same 30 days. | Customers · Investigate a change in customer activity. |

For U1 and U2, include customer accounts open at the start and still enabled at the cutoff. Exclude staff, tests, and guests. Count by account across devices.

The 24-hour and 30-day windows are proposed business choices. The owner can change them in phase 2. An idle cart can still become an order.

### Audit the current results

The cutoff is July 1, 2026 at 00:00 UTC. The order period starts June 30 at 00:00 UTC and excludes the cutoff.

- **Carts.** The 2 eligible carts are 72 and 48 hours old. Their last shopper changes were 5 and 30 hours ago.
- **Orders.** Three successful payment messages refer to 2 distinct orders first paid on June 30. The existing report shows 3.
- **Customers.** Of 5 eligible accounts, 2 have saved cart edits or orders. The fictional event list covers the complete 30-day window.

| KPI | Expected result | Practical check |
| --- | ---: | --- |
| C1 | 2 carts | Exclude a third cart that already became an order. |
| C2 | 1 idle cart | Include the 30-hour cart. An automatic cleanup write cannot reset the shopper clock. |
| C3 | 60 hours | Sort 48 and 72. Their midpoint is 60. |
| O1 | 2 orders | Count the retried message once for its order. |
| U1 | 2 active customers | Keep 1 account active even if it has several qualifying actions. |
| U2 | 3 inactive customers | Subtract the 2 active customers from the same 5 eligible accounts. |

If the activity log has a retention gap, the inactive count is **Unknown**. An empty log on its own cannot prove inactivity.

### How this store can implement each KPI

| KPI | Implementation for the private page | Data to read on the server |
| --- | --- | --- |
| C1 | On private Carts, count the store's distinct eligible cart keys in the status snapshot. Show the cutoff. Test the ordered-cart exclusion. | Use the store's cart snapshot at the cutoff. Read cart key, state, and whether the cart has items. |
| C2 | On private Carts, compare the last shopper change with the cutoff for every C1 cart. Capture missing shopper changes in the cart service after approval. Test the exact 24-hour boundary. | Use the eligible C1 carts and the last shopper change for each cart. A missing change time can leave the count unknown. |
| C3 | On private Carts, compute hours since creation for each C1 cart. Display the median. With zero eligible carts, show No eligible records. | Use the creation time of each eligible C1 cart and the same cutoff. Check missing times before calculating the median. |
| O1 | On private Orders, group payment confirmations by store and order. Use the first paid time. Test a retry and an order paid at the next midnight. | Use the order, store, and first paid time in the confirmed payments. Keep the order key across payment retries. |
| U1 | On private Customers, join eligible accounts to same-store cart edits and paid orders in the window. Count each account once. Test multiple devices. | Use accounts open at the window start and enabled at cutoff. Exclude staff, tests, and guests. Join actions by store and account. |
| U2 | On private Customers, subtract U1 from the same eligible set only after checking source coverage. Show Unknown for an incomplete read. Test missing history. | Use the U1 population, time window, and account key. Qualifying actions are saved cart edits and paid orders. Check all activity sources. |

### Prepare the implementation prompts

These draft instructions describe the fictional store. For a real app, the assistant replaces these source descriptions with evidence from the selected project.

| KPI | Copy-ready work for the approved page |
| --- | --- |
| C1 | Read C1 and its acceptance test in `docs/STORE-WALKTHROUGH.md`, version 1. After approval, count distinct eligible cart keys on private Carts for this store. Expect 2 and exclude the ordered cart. |
| C2 | Read C2 and C1 in `docs/STORE-WALKTHROUGH.md`, version 1. After approval, show open carts idle for at least 24 hours on the store owner's Carts page. Test the shopper clock and expect 1. |
| C3 | Read C3 and C1 in `docs/STORE-WALKTHROUGH.md`, version 1. After approval, show median hours since creation on private Carts for this store. Expect 60 hours for the supplied carts. |
| O1 | Read O1 and its acceptance test in `docs/STORE-WALKTHROUGH.md`, version 1. After approval, count distinct orders by first paid time on the store owner's Orders page. Expect 2 after the retry. |
| U1 | Read U1 and its population in `docs/STORE-WALKTHROUGH.md`, version 1. After approval, count active accounts on the store owner's Customers page using the defined actions and 30-day window. Expect 2 and check duplicate activity. |
| U2 | Read U2 and U1 in `docs/STORE-WALKTHROUGH.md`, version 1. After approval, show the inactive count on the store owner's Customers page only with complete activity history. Expect 3, or Unknown for a missing period. |

Each prompt uses version 1, the private store-owner scope, the definition above, and its expected result. Reuse the existing server access checks. Return only permitted totals to each page.

### Expand one page when you need detail

> Expand C2 on the Carts page. Show how many open carts were idle for under 24 hours, 24–47 hours, or 48 hours and longer.

Use exact intervals of less than 24, at least 24 but less than 48, and at least 48 hours. The example gives counts of 1, 1, and 0. The last 2 groups add up to C2.

Record the new view under C2. Keep its audience, eligible population, and cutoff. Ask for a decision before adding the groups to the page.

## Phases 2 to 6

| Phase | What happens next |
| --- | --- |
| 2 · Review and approve | The owner chooses the rule, window, page, and audience for each KPI. Record which local changes the owner authorized. |
| 3 · Implement | Apply the selected prompts to the store app. Add approved server calculations and show the results on the selected private pages. |
| 4 · Validate | Check the 6 expected results, threshold boundaries, missing data, and a second store with matching keys. Fix and retest confirmed bugs. |
| 5 · Release for user testing | Release the tested version to the authorized test store. Give the owner the pages, inputs, and expected values. Record their response. |
| 6 · Offer a sample dashboard | Ask if the owner wants a sample. Use the chosen rules and the source findings to build the dashboard and its connection guide. |

The [illustrated store report](../examples/store-findings.pdf) uses this register and its fictional acceptance tests. For an editable chart, see the [store sample](CHART-EXAMPLES.md).
