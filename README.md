# Web KPI System

**Turn a business question into a dashboard you can edit.** Use Codex or Claude Code to find the numbers that matter and check them against your records.

<a id="what-did-the-sales-report-miss"></a>
<a id="what-a-recommendation-looks-like"></a>

![Birch Paper, a fictional notebook store. From May to June, paid orders rose from 70 to 90 and unpaid checkouts doubled from 30 to 60.](docs/assets/checkout-story.jpg)

<a id="start-a-review"></a>
<a id="try-an-example-without-connecting-anything"></a>

**[Try the demo](docs/EXAMPLES.md#try-the-store)** · **[Install the skill](docs/INSTALL.md)**

Birch Paper, a fictional notebook store, took 20 more paid orders in June than in May. Yet the share of checkouts that ended in a sale fell from **70% to 60%**. Where did shoppers stop?

<a id="the-5-phases-of-a-guided-review"></a>
<a id="the-6-phases"></a>
<a id="how-it-works"></a>

## The six phases

Start with a question, a few notes or a report you already use. A key performance indicator (KPI) is a number that helps you decide what to do next.

![The six phases. 1. Discover what the records show. 2. Choose your KPIs. 3. Build the count. 4. Check the totals. 5. Release for testing with approval. 6. Connect and verify the dashboard.](docs/assets/six-steps.png)

Your assistant calls the first two phases **Discover** and **Choose**. It guides you through the remaining four under **Put it to work**.

<a id="make-the-dashboard-yours"></a>
<a id="phases-1-and-2--find-the-right-numbers"></a>

### Find the right number

Birch Paper already tracks paid orders. The owner wants to see how often a checkout ends without payment. That number is waiting under **Add KPI**.

![Phases 1 and 2. Adding Unpaid checkouts reveals 60 in June, up 30 from May.](docs/assets/add-a-number.png)

Try a suggestion, give checkout its own page or move a chart to the top. You can [edit and save a copy](docs/DASHBOARD.md#edit-and-save-a-copy) before connecting any business data.

<a id="phases-3-and-4--build-and-check-the-count"></a>

### Know what counts

With your approval, the assistant builds the calculation locally and checks it against the original records. For Birch Paper, each checkout counts once, even if the store gets two payment alerts.

![Phases 3 and 4. In June, 150 checkouts started and 90 reached full payment. That leaves 60 unpaid, or 40 percent.](docs/assets/check-a-number.png)

**Missing records stay marked Unknown.** A zero means the records confirm there were none. [Check the store calculation](docs/CHART-EXAMPLES.md#check-the-orders-and-sales)

<a id="bring-in-your-business-data"></a>
<a id="phases-5-and-6--test-and-connect-your-dashboard"></a>

### Put your dashboard to work

You decide when to release a version for testing, where it runs and who can see it. Your dashboard can live in your existing app, on Azure, on Google Cloud or on Vercel.

![Phases 5 and 6. The editable store dashboard has Overview and Checkout pages. June shows 90 paid orders, 1,600 dollars in net sales and a 60 percent paid checkout rate.](docs/assets/store-dashboard.png)

**Setup progress and live data have separate checks.** The sample below has all four setup questions reviewed. Its four live connections still need verification.

![The private setup plan uses Vercel, with three KPIs from Azure and one from activity logs. It shows 100 percent reviewed and zero of four connections verified.](docs/assets/connection-plan.png)

With permission, the assistant connects each source, refreshes the dashboard and checks the results against your records. [See how to connect your numbers](docs/DASHBOARD.md#set-up-your-dashboard)

## When your app grows

![A new Returns page raises a question. How many returns need a refund? Review the new page and choose what to add.](docs/assets/new-pages.jpg)

Ask for a review when you add a page. The assistant returns to **Phase 1** for the change and keeps earlier decisions that still apply.

> We added a Returns page. Keep my current KPI choices. Review the new page and show me any useful additions in an updated sample.

You choose which suggestions to add. Reviews run on request. The skill doesn’t monitor your repository in the background.

## What you keep

- **A short summary** of what you learned and what to check next.
- **A private tracking list** with your decisions and the rules behind each number.
- **An editable dashboard** with your pages, charts and a plan for live updates.

**[Start your first review](docs/BEGINNERS-GUIDE.md)** · [Continue a review](docs/BEGINNERS-GUIDE.md#stop-and-resume) · [Explore more examples](docs/EXAMPLES.md)

## Companion skills

![Style keeps the design consistent, KPI tracks what matters and Test helps plan quality checks.](docs/assets/companion-tools.png)

Use [Web Style System](https://github.com/ThoseGormans/web-style-system) to review your design. [Web Test System](https://github.com/ThoseGormans/web-test-system) helps plan tests for pages and APIs and is still in development.

---

<a id="find-help"></a>
<a id="developer-checks"></a>

[All guides](docs/README.md) · [Help](docs/HELP.md) · [Developer checks](docs/PROJECT.md) · [Contribute](CONTRIBUTING.md) · [Security](SECURITY.md)

<a id="credits"></a>
<a id="license-and-citation"></a>

Created by [David Gorman](https://www.linkedin.com/in/davidlgorman/) · [MIT License](LICENSE) · [Credits and citation](docs/LICENSING.md)

<a id="buy-me-a-coffee"></a>

If this helped you spot something worth checking, [buy me a coffee on Venmo](https://venmo.com/u/BeastISNT) or [open the QR code](docs/assets/venmo.jpg).
