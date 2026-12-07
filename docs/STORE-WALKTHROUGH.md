# Which numbers should an online store track?

**Start with the store owner's questions.**

> Which carts need attention? How many orders did we receive? How many customers were active in the last 30 days?

This fictional store has a public cart and checkout. Its private pages are Carts, Orders, and Customers. The owner may see totals for this store.

## Phase 1 · Define and audit

The assistant asks **What do people use your app to do?** Here, the owner already said that shoppers can buy products. The assistant can start the store review.

The fictional order summary counts successful payment messages. The cart page shows individual carts. The customer page lists enabled accounts.

The owner wants high-level key performance indicators (KPIs) on the 3 private pages. This example shows the finished definitions from separate conversations about each KPI. The report is version 2. Each counting rule is version 1. The example uses Coordinated Universal Time (UTC).

| ID and category | KPI and definition | Owner page and action |
| --- | --- | --- |
| C1 · Cart activity | **Open carts.** Count each open cart with items once at the end of the period. Exclude carts that became orders, expired, or were deleted. | Carts · See how many carts still have items waiting for checkout. |
| C2 · Cart activity | **Idle carts.** Count open carts with items if the shopper last changed the cart at least 24 hours before the cutoff. | Carts · Find out whether shoppers have trouble at checkout. |
| C3 · Cart activity | **Median open cart age.** Sort the open carts in C1 by age in hours and take the middle age. For an even count, average the 2 middle ages. | Carts · Compare open cart ages from day to day. |
| O1 · Orders | **Paid orders.** Count each order once on the day of its first successful payment. Use Coordinated Universal Time (UTC). | Orders · Use the count to plan how many orders to pack. |
| U1 · Customer activity | **Active customers.** Count eligible accounts with a saved cart change or paid order in the last 30 days. Count each account once. | Customers · See how many customers used their carts or paid for orders. |
| U2 · Customer activity | **Inactive customers.** Count eligible accounts with no saved cart change and no paid order in the same 30 days. | Customers · Compare periods to see how many customers went 30 days without a cart change or paid order. |

For U1 and U2, include customer accounts open at the start and still enabled at the cutoff. Exclude staff, tests, and guests. Count by account across devices.

The fictional owner selected the 24-hour and 30-day windows during Phase 1. An idle cart can still become an order.

### Who and what to include

**Audience for all six definitions.** The store owner.

| KPI | Eligible records | Period | Exclusions |
| --- | --- | --- | --- |
| C1 | This store's carts with items. | At the June 30 cutoff in UTC. | Exclude converted, expired, and deleted carts. |
| C2 | Open carts with items under C1. | At the June 30 cutoff in UTC. | Ignore automatic updates to the cart. |
| C3 | Open carts with items under C1. | At the June 30 cutoff in UTC. | Exclude converted, expired, and deleted carts. |
| O1 | Orders for this store. | June 30, 2026 in UTC. | Exclude unpaid orders and repeat messages. |
| U1 | Accounts open at the start and enabled at the end. | The 30 days before the July 1 UTC cutoff. | Exclude staff, test accounts, and guests. |
| U2 | The same eligible customer accounts as U1. | The 30 days before the July 1 UTC cutoff. | Exclude staff, test accounts, and guests. |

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

### Examples and measurement gaps

| KPI | Worked example | Measurement gap |
| --- | --- | --- |
| C1 | Two open carts with items and one converted cart give 2 open carts. | Historical counts need cart state at each cutoff. |
| C2 | Two carts last changed 5 and 30 hours ago give 1 idle cart. | Missing shopper change times can affect the count. |
| C3 | Carts aged 48 and 72 hours have a median age of 60 hours. | A missing creation time can change the median. |
| O1 | Three payment messages for 2 distinct orders give 2 paid orders. | The live source for first payments needs a check. |
| U1 | Two of 5 eligible accounts made a cart change or paid. The active count is 2. | Missing days can hide activity. |
| U2 | Five eligible accounts and 2 active accounts give 3 inactive accounts. | Missing days can make active accounts appear inactive. |

### Excluded recommendations

The owner excluded none.

### How this store can implement each KPI

| KPI | Implementation for the private page | Data to read on the server |
| --- | --- | --- |
| C1 | On the private Carts page, show the count and its end time. Exclude any cart that became an order. | Use this store's cart list at the end of the period. Read each cart's identifier, state, and item count. |
| C2 | Use the last shopper change to count idle carts on private Carts. If times are missing, seek approval to record changes. Test a cart at exactly 24 hours. | Read the last shopper change for each C1 cart. If a missing time could change the count, show Unknown. |
| C3 | On the private Carts page, show the median hours from cart creation to the cutoff. If C1 has no carts, show No eligible records. | Use each C1 cart's creation time and the same cutoff. Look for missing times. |
| O1 | On the private Orders page, group each store's confirmations by order number. Use the first payment time. Test a repeat message and a payment at midnight. | Use each confirmed payment's store, order number, and time. Repeated messages for an order must share its order number. |
| U1 | On private Customers, count each eligible account with a saved cart change or paid order during those 30 days. Test 1 account on 2 devices. | Use accounts open at the start and enabled at the end. Exclude staff, test accounts, and guests. Match activity by store and account. |
| U2 | On private Customers, subtract the active count from the eligible account count. Show Unknown if any activity records are missing. Test a missing day. | Use the same accounts, account identifiers, and 30 days as U1. Read all cart and order records for that period. |

### Prepare the implementation prompts

These draft instructions describe the fictional store. Use them only after the owner authorizes the specific app changes. For a real app, use evidence from that project.

| KPI | Copy-ready work for the approved page |
| --- | --- |
| C1 | Read C1 and its acceptance test in `docs/STORE-WALKTHROUGH.md`, report version 2. After authorization for local edits, count distinct eligible cart keys on private Carts for this store. Expect 2 and exclude the ordered cart. |
| C2 | Read C2 and C1 in `docs/STORE-WALKTHROUGH.md`, report version 2. After authorization for local edits, show open carts idle for at least 24 hours on the store owner's Carts page. Test the shopper clock and expect 1. |
| C3 | Read C3 and C1 in `docs/STORE-WALKTHROUGH.md`, report version 2. After authorization for local edits, show median hours since creation on private Carts for this store. Expect 60 hours for the supplied carts. |
| O1 | Read O1 and its acceptance test in `docs/STORE-WALKTHROUGH.md`, report version 2. After authorization for local edits, count distinct orders by first paid time on the store owner's Orders page. Expect 2 after the retry. |
| U1 | Read U1 and its population in `docs/STORE-WALKTHROUGH.md`, report version 2. After authorization for local edits, count active accounts on the store owner's Customers page using the defined actions and 30-day window. Expect 2 and check duplicate activity. |
| U2 | Read U2 and U1 in `docs/STORE-WALKTHROUGH.md`, report version 2. After authorization for local edits, show the inactive count on the store owner's Customers page only with complete activity history. Expect 3, or Unknown for a missing period. |

Each prompt uses counting rule version 1 from report version 2. Reuse the existing server access checks. Return only permitted totals to each page.

### Expand one page when you need detail

> Expand C2 on the Carts page. Show how many open carts were idle for under 24 hours, 24–47 hours, or 48 hours and longer.

Use exact intervals of less than 24, at least 24 but less than 48, and at least 48 hours. The example gives counts of 1, 1, and 0. The last 2 groups add up to C2.

Record the new view under C2. Keep its audience, eligible population, and cutoff. Ask for a decision before adding the groups to the page.

## Phases 2 to 6

The PDF and this register are ready for the fictional owner's review. Phase 1 remains open until the owner approves report version 2. The later steps below show what can happen after that approval.

| Phase | What happens next |
| --- | --- |
| 2 · Review and approve | Use the approved rules, windows, pages, and audiences. Record which changes the owner wants to implement. Ask separately for permission to edit the app. |
| 3 · Implement | Apply the selected prompts to the store app. Add approved server calculations and show the results on the selected private pages. |
| 4 · Validate | Check the 6 expected results, threshold boundaries, missing data, and a second store with matching keys. Fix and retest confirmed bugs. |
| 5 · Release for user testing | Release the tested version to the authorized test store. Give the owner the pages, inputs, and expected values. Record their response. |
| 6 · Offer a sample dashboard | Ask if the owner wants a sample. Use the chosen rules and the source findings to build the dashboard and its connection guide. |

The [illustrated store report](../examples/store-findings.pdf) uses this register and its fictional acceptance tests. For an editable chart, see the [store sample](CHART-EXAMPLES.md).
