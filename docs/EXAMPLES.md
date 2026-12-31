# Try a dashboard

[Web KPI System](../README.md) · [All guides](README.md) · [Install](INSTALL.md) · [Dashboard controls](DASHBOARD.md)

Every example here uses fictional data. The dashboards open in a browser and work offline.

[Reviews and search](#try-reviews-and-search) · [Store checkouts](#try-the-store) · [Returns](#try-a-new-returns-page)

## Try reviews and search

**Which customer reviews need a reply? How often do people click a search result for the store?** Try both questions in a separate Birch Paper sample.

Download the [reviews and search dashboard](../skills/web-kpi-system/assets/visibility.html). If GitHub shows code, select **Download raw file**. Open `visibility.html` in your browser.

![Birch Paper sample with search clicks, review totals, average rating and a breakdown by review source.](assets/reviews-and-search.jpg)

1. On **Overview**, start with **30 days**. June had **32 reviews**. Select Google, Shop or Yelp to see reviews from that source.
2. Open **Reviews** from the menu and select **Needs reply**. Five reviews are waiting. Select the **2** in the rating breakdown to find the customer who ordered lined notebooks and received blank pages. **Mark as replied** changes only the sample and sends no message.
3. Open **Search & SEO**. The store appeared in search results **199,545 times** and received **11,988 clicks**. Select **3 issues**, then **All notebooks** to see a suggested page title.

Try **7 days** or **90 days** to compare periods. Switch **3D** on or off.

**Make a page for your team.** Select **Add page**, enter **Team** and select **Create page**. Open **Add KPI** and select **Add** beside **Needs a reply**. Repeat for **Search clicks**. Use **Edit** to move or remove cards and **Save a copy** to keep your changes.

This sample uses fictional numbers. It reads no customer accounts or live search reports. For your own business, [choose what to track](../skills/web-kpi-system/references/reviews-and-search.md) or [try the standard editable dashboard](#try-the-store).

## Try the store

**How many checkouts ended without payment?** Try finding the answer at Birch Paper.

1. Open the [store dashboard file](../examples/store.html). If GitHub shows code, select **Download raw file**. You can also [get the full project](INSTALL.md#get-the-files).
2. Open the downloaded `store.html` in your browser. From the full project, open `examples/store.html`.
3. Select **Add KPI**. Under **Other numbers**, select **Add** beside **Unpaid checkouts**.

**June had 60 unpaid checkouts.** Of the 150 checkouts that started, 90 led to payment. In May, 70 of 100 did. The store took more orders in June while a smaller share of checkouts ended in a sale.

Select **Details** on the new card to see the monthly values. Select **Save a copy** to keep your changes. Want a page just for checkout? [Start with the original file and add a page](BEGINNERS-GUIDE.md#try-the-sample).

[Check the math](CHART-EXAMPLES.md#online-store--birch-paper) · [Follow a separate store review about duplicate payment alerts](STORE-WALKTHROUGH.md) · [Read that review’s full report](../examples/store-findings.pdf)

## Try a new Returns page

**How many returns still need a refund?** Open the dashboard page you want. Select **Add KPI**. Under **New suggestions**, select **Add** beside **Returns awaiting refund**. The widget shows 3 returns still waiting at the end of June.

![The Returns suggestions show which number you can try and which needs setup.](assets/kpi-picker.png)

[Give Returns its own dashboard page](MAINTENANCE.md#try-a-suggestion) and see why the average wait is still unknown. For your own app, you can [ask for new suggestions whenever a page changes](MAINTENANCE.md#check-every-page-change).

## Try a subscription service

**Collections stayed at $1,550. What changed?** Elm Bulletin collected $200 more from subscriptions and $200 less from ads in June. Compare the two charts to see why those changes are easy to miss.

[![Elm Bulletin’s six-month dashboard compares subscription fees, ad payments and paying subscriptions.](service-preview.png)](CHART-EXAMPLES.md#subscription-service--elm-bulletin)

[Open the service dashboard file](../examples/service.html) · [See the calculations](CHART-EXAMPLES.md#subscription-service--elm-bulletin)

## Try a repair service

**Should the manager staff for six requests or two?** One report counted entries for a button press. The other counted saved requests. [See which number to use](EXAMPLE.md).

[![Alder Repairs compares two saved requests with six website entries and flags one task for follow-up.](dashboard-preview.png)](EXAMPLE.md#try-the-offline-dashboard)

[Open the repair dashboard file](../skills/web-kpi-system/assets/dashboard.html) · [Follow the repair example](DASHBOARD.md#try-the-example)

## Explore more examples

**Did a member book a class or just sign in?** Three sign-ins by one member tell you how often that account signed in. A booking needs its own confirmation. These two examples include local setup steps for developers.

- [Studio](STUDIO.md) compares confirmed bookings, sign-ins and distinct accounts over several days. Try updating the dashboard from daily summaries.
- [Cedar Classes](CEDAR.md) shows the owner three confirmed bookings in a week. The completion rate stays unknown because the service has no record of how many bookings people started.

These reports and tracking lists show earlier reviews. Use [your first review](BEGINNERS-GUIDE.md) for the current steps.

| Business question | Read the evidence | Explore the dashboard |
| --- | --- | --- |
| How can a shop check four numbers from different sources? | [Report](../examples/multi-source-findings.pdf) · [Tracking list](../examples/multi-source-register.md) | [Dashboard](../examples/multi-source.html) · [Guide](../examples/multi-source-guide.md) |
| Which inventory totals can the owner trust? | [Report](../examples/inventory-findings.pdf) · [Tracking list](../examples/inventory-register.md) · [Calculations](../tests/inventory/review.md) | [Dashboard](../examples/inventory.html) · [Guide](../examples/inventory-guide.md) |

- **Class bookings** · The service saved three bookings. Can it tell how often a visitor finishes booking? [Report](../examples/booking-findings.pdf) · [Tracking list](../examples/booking-register.md)
- **Service interruptions** · Two of four catalog requests failed in a minute. What can the team say about the rest of the day? [Report](../examples/http-503-findings.pdf) · [Tracking list](../examples/http-503-register.md)

[Start with your business](BEGINNERS-GUIDE.md#start-the-guided-review) · [Plan a live dashboard with AI](LIVE-DASHBOARD.md)
