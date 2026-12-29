# Try 2 dashboards with monthly charts

[Web KPI System](../README.md) · [All examples](EXAMPLES.md) · [Dashboard guide](DASHBOARD.md)

**Can paid orders rise while the checkout success rate falls?** [Birch Paper](#online-store--birch-paper) shows how. At [Elm Bulletin](#subscription-service--elm-bulletin), an unchanged total hides a shift in how the business earns money.

Both dashboards use fictional monthly totals from January through June 2026. You can open them offline without installing the skill or signing in to an app.

## Open a dashboard

1. [Get the full project](INSTALL.md#get-the-files) for your version of the guide.
2. Extract the ZIP file.
3. Double-click `examples/store.html` or `examples/service.html` in the extracted folder.
4. Select a chart to see every monthly value.
5. Select **Details** for a measure to see its counting rule and source.

If you see code, use **Open with** to select your browser. See the [dashboard guide](DASHBOARD.md#edit-and-save-a-copy) to edit and save your copy.

With **Both**, the starting cards show the June value and a chart for 6 months. **Checked** applies only to the arithmetic in the tables below.

All rule decisions remain **Pending**. The examples cannot confirm what your app measures.

## Change what you see

1. Select **Edit dashboard**.
2. Under **Display**, choose **Numbers**, **Charts**, or **Both**.
3. Select **Apply changes** to preview your edits.

To change 1 chart, select **Edit** beside its number before you apply your changes. Under **Chart**, choose **Bars**, **Line**, or **None**.

**Numbers** hides the graphs and keeps the history. **Charts** shows the graph first. If a measure has no chart, you see its value or data status.

Open **Details** to compare the exact monthly values with the tables below.

## Add another number

Select **Add KPI** on the page you want to change. For the store’s monthly charts, look under **Other numbers**. Select **Add** beside a suggestion.

| Dashboard | Count | Amount |
| --- | --- | --- |
| Birch Paper | **Unpaid checkouts** · 60 checkouts | **Item refunds** · 80 USD |
| Elm Bulletin | **Refunded subscriptions** · 3 subscriptions | **Ad refunds** · 0 USD |

Use **Save a copy** to keep the change. [Try adding a page for checkout](BEGINNERS-GUIDE.md#try-the-sample).

### Why the Returns cards have no chart

Birch Paper’s new Returns page has records for June only. The store started with no unpaid refunds, approved 7 returns and paid 4 in full. [Add the Returns awaiting refund widget](MAINTENANCE.md#try-a-suggestion) to see **3 returns** at the end of June. A trend needs at least two comparable periods.

**Average time to refund** stays **Unknown** because the store lacks approval and refund times. The $80 in **Item refunds** tells you how much the store paid, without showing how long each customer waited.

## Online store · Birch Paper

![The store dashboard shows paid orders, net sales, and the paid checkout rate from January through June.](store-preview.png)

**Paid orders rose from 70 in May to 90 in June.** Checkout starts rose from 100 to 150. The share that led to payment fell from 70% to 60%. That is a drop of 10 percentage points.

Check where buyers stopped before you change the payment process. The figures alone cannot explain why they stopped.

### Check the orders and sales

Each checkout can produce 1 paid order. Each order contains 1 notebook priced at 20 US dollars (USD) before discounts.

| Monthly totals | Jan | Feb | Mar | Apr | May | Jun |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Eligible checkout starts | 80 | 100 | 80 | 120 | 100 | 150 |
| Unpaid checkouts | 48 | 45 | 40 | 48 | 30 | 60 |
| **E1 · Paid orders** | **32** | **55** | **40** | **72** | **70** | **90** |
| Item discounts (USD) | 40 | 100 | 60 | 90 | 100 | 120 |
| Confirmed item refunds (USD) | 20 | 60 | 40 | 50 | 20 | 80 |
| **E2 · Net sales (USD)** | **580** | **940** | **700** | **1300** | **1280** | **1600** |
| **E3 · Paid checkout rate** | **40%** | **55%** | **50%** | **60%** | **70%** | **60%** |

Each paid checkout reached full payment in the month it started. Abandoned and cancelled checkouts count as unpaid. The counts exclude tests and repeated attempts.

| Measure | June calculation |
| --- | --- |
| Paid orders | 150 starts − 60 unpaid checkouts = **90 orders** |
| Net sales | (90 × 20) − 120 in discounts − 80 in refunds = **1600 USD** |
| Paid checkout rate | 90 paid checkouts ÷ 150 eligible starts × 100 = **60%** |

Count each paid order once, even after a refund. Subtract each full or partial item refund once from sales. Exclude shipping charges.

## Subscription service · Elm Bulletin

![The service dashboard shows subscription fees, advertising payments, and paying subscriptions from January through June.](service-preview.png)

**After refunds, the service collected 1550 USD in both May and June.** In June it collected 200 USD more from subscriptions and 200 USD less from ads.

Check unpaid ad invoices before you estimate next month’s collections. A payment delay can reduce collections even if advertisers buy the same number of ads.

### Check the fees and ad payments

The monthly fee is 10 USD per subscription. Each subscription has at most 1 settled fee per month. In this example, all subscription refunds cover the full fee.

| Monthly totals | Jan | Feb | Mar | Apr | May | Jun |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Subscriptions with a settled fee | 55 | 68 | 60 | 89 | 104 | 123 |
| Subscriptions with a full refund | 5 | 3 | 2 | 4 | 4 | 3 |
| **P3 · Paying subscriptions** | **50** | **65** | **58** | **85** | **100** | **120** |
| **P1 · Subscription fees collected (USD)** | **500** | **650** | **580** | **850** | **1000** | **1200** |
| Settled ad payments (USD) | 330 | 500 | 410 | 310 | 570 | 350 |
| Confirmed ad refunds (USD) | 30 | 0 | 50 | 10 | 20 | 0 |
| **P2 · Ad payments received (USD)** | **300** | **500** | **360** | **300** | **550** | **350** |

Count each subscription once if the service kept a fee for that month, even after cancellation. Exclude free trials, unpaid renewals, and duplicate charges. Exclude unpaid ad invoices from collections.

| Measure | June calculation |
| --- | --- |
| Paying subscriptions | 123 subscriptions − 3 with full refunds = **120 subscriptions** |
| Subscription fees collected | 120 × 10 = **1200 USD** |
| Ad payments received | 350 in payments − 0 in refunds = **350 USD** |

## Rules for both examples

Each month starts at midnight on day 1 in Coordinated Universal Time (UTC). Midnight on day 1 of the next month belongs to that next month. The June cutoff is July 1, 2026 at 00:00 UTC.

In both examples, refunds occur in the same month as the original payment. The amounts exclude tax. Neither example deducts costs or calculates profit.

## Ask for your own charts

Ask for an offline chart with your chosen measures or monthly totals. The sample uses your selected periods and counting rules.

> Use $web-kpi-system to create a local dashboard called Monthly sales for the store owner. Use only the attached monthly totals. Choose Both.
>
> Use bars for counts and lines for rates. Leave missing months unknown. Show which payments and refunds count.

The assistant asks about remaining choices 1 at a time. You receive `KPI-dashboard.html` and `IMPLEMENTATION.md`. Keep both files private.
