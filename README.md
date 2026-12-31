# Web KPI System

**New page in your app? Find out what it can tell you.** Web KPI System helps you choose useful business numbers and turn them into dashboard widgets with Codex or Claude Code.

**[Phase 7 · Continual KPI monitoring](#phase-7--continual-kpi-monitoring)** · **[Build a live dashboard with AI](#optional-build-a-live-dashboard-with-ai)**

<a id="what-did-the-sales-report-miss"></a>
<a id="what-a-recommendation-looks-like"></a>

![Birch Paper, a fictional notebook store. From May to June, paid orders rose from 70 to 90 and unpaid checkouts doubled from 30 to 60.](docs/assets/checkout-story.jpg)

<a id="start-a-review"></a>
<a id="try-an-example-without-connecting-anything"></a>

**[Try the store](docs/EXAMPLES.md#try-the-store)** · **[Try reviews & SEO](docs/EXAMPLES.md#try-reviews-and-search)** · **[Install the skill](docs/INSTALL.md)**

Birch Paper, a fictional notebook store, took 20 more paid orders in June than in May. Yet the share of checkouts that ended in a sale fell from **70% to 60%**. Where did shoppers stop?

<a id="the-5-phases-of-a-guided-review"></a>
<a id="the-6-phases"></a>
<a id="the-six-phases"></a>
<a id="how-it-works"></a>

## The seven phases

A key performance indicator (KPI) is a number that helps you decide what to do next. Start with a question or a report you already use.

**Phase 7 keeps going as your app grows.** When you include KPI checks in development, your assistant reviews new and updated pages. It adds useful discoveries to **Add KPI → New suggestions** in your updated dashboard. You choose which ones become widgets and where they go.

![1. Discover what the records show. 2. Choose your KPIs. 3. Build the count. 4. Check the totals. 5. Release for testing with approval. 6. Optionally connect and verify live results. 7. Continual KPI monitoring finds new widgets as you develop pages.](docs/assets/seven-steps.png)

Start with **“Build my dashboard.”** You can keep the working sample, request a check of your totals or ask for help connecting your own records.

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

<a id="phases-5-and-6--test-and-connect-your-dashboard"></a>
<a id="put-your-dashboard-to-work"></a>

### Make it yours

Try a different chart, rename a widget or give each team its own page. Save a copy to keep your changes. You can continue finding KPIs while the dashboard is still a sample.

![Phases 5 and 6. The editable store dashboard has Overview and Checkout pages. June shows 90 paid orders, 1,600 dollars in net sales and a 60 percent paid checkout rate.](docs/assets/store-dashboard.png)

## Which reviews need a reply?

Birch Paper earned **4.6 out of 5 stars** in June. One customer ordered lined notebooks and got blank pages. Open **Reviews** and select **Needs reply** to find that two-star review and **4 others** still waiting for a response.

![Birch Paper’s June dashboard shows 32 reviews, average ratings by source and 11,988 clicks from search.](docs/assets/reviews-and-search.jpg)

**How are people finding the store?** Open **Search & SEO** to compare clicks over time. Select **3 issues** to see which pages need attention and what to change.

**[Try the reviews and search dashboard](docs/EXAMPLES.md#try-reviews-and-search)** · Switch **3D** on or off, add a page and choose your own widgets. The sample works offline with fictional data.

<a id="when-your-app-grows"></a>
<a id="phase-7--maintenance"></a>

## Phase 7 · Continual KPI monitoring

> Check for new KPIs whenever we change a page.

Ask once and agree where to save that instruction for future work. When your assistant works on a page, it checks what the app records, reuses existing KPIs and offers new ones. It flags changes that could affect an old total. Your layout and earlier choices stay in place.

![A new Returns page raises a question. How many returns need a refund? Review the new page and choose what to add.](docs/assets/new-pages.jpg)

Birch Paper adds a Returns page. June started with no refunds waiting. The team approved 7 returns and refunded 4 in full. What should the store check first?

> **Update my dashboard · 100% reviewed (1 of 1)**
>
> **3 returns still need a refund.** To see how long refunds take, we also need the approval and payment times.

![Add KPI shows two new suggestions for Returns. Returns awaiting refund is ready to try. Average time to refund needs setup.](docs/assets/kpi-picker.png)

**Add the widget in three steps**

1. Open the dashboard page you want or select **Add page**.
2. Select **Add KPI** and look under **New suggestions**.
3. Select **Add** beside **Returns awaiting refund**. The widget shows **3 returns**.

Checks run during development with your assistant. If someone changes the app elsewhere, say **“Update my dashboard.”** No background service runs between sessions.

**[Try the Returns example](docs/MAINTENANCE.md#try-a-suggestion)** · [Set up ongoing checks](docs/MAINTENANCE.md#check-every-page-change)

<a id="optional-build-a-live-dashboard-with-ai"></a>
<a id="bring-in-your-business-data"></a>

## Optional · Build a live dashboard with AI

> Help me build a live dashboard using my current setup.

Your assistant checks what you already have permission to use. It looks for your existing app, sign-in, reports and hosting. It suggests where the dashboard should live and asks one question at a time about anything still missing.

For example, your app might run on Vercel, with sales in Azure and activity in logs. The assistant can show you how to bring those numbers together on a private page. It can also work with Google Cloud or an existing reporting system.

![The private setup plan uses Vercel, with three KPIs from Azure and one from activity logs. All four setup questions are reviewed. Zero of four live connections are verified.](docs/assets/connection-plan.png)

In the [store sample](docs/EXAMPLES.md#try-the-store), select **Set up live data**. Choose **Help me decide** if you’re unsure where to start. Select **Save setup plan** to get a private file and a message to copy into chat.

![The download explains how to ask an AI assistant to review your current setup and show you a plan before making changes.](docs/assets/live-ai.png)

**You decide when to connect.** With approval, the assistant helps build the first connection, refreshes one total and checks it against your records. Then it repeats the check for each selected KPI. Publishing needs your approval too.

**[Follow the live dashboard guide](docs/LIVE-DASHBOARD.md)** · [See how to connect your numbers](docs/DASHBOARD.md#set-up-your-dashboard)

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
