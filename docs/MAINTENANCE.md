# Phase 7 · Continual KPI monitoring

<a id="keep-your-dashboard-up-to-date"></a>

[Web KPI System](../README.md) · [All guides](README.md) · [Dashboard controls](DASHBOARD.md)

When you add or change an app page, the assistant looks for useful new numbers. It puts them in **Add KPI → New suggestions** in your updated sample. You decide which ones become widgets on your dashboard.

## Check every page change

To include this check in future work, tell your assistant once for the project.

> Check for new KPIs whenever we change a page.

In the sample, you can copy that request from **Add KPI → How do I get suggestions for new pages?** Paste it into your assistant’s chat.

The assistant saves your choice with the private review when it can. With your approval, it can also add a reminder to the project instructions so future assistants know to use Web KPI System.

The check runs while the assistant uses this skill to work on your project. It keeps your choices and layout. No background service runs between tasks.

**Prefer a single check?** Just say what changed.

> Update my dashboard. We added a Returns page. What should I track?

![A new Returns page at a notebook store raises a question. How many returns need a refund?](assets/new-pages.jpg)

## What the assistant found

At Birch Paper, a fictional store, June started with no refunds waiting. Staff approved 7 returns for a refund. They refunded 4 in full.

> **Update my dashboard · 100% reviewed (1 of 1)**
>
> **3 returns still need a refund.** Check these first. To see how long refunds take, we need the approval and payment times.

The assistant checked one page and found two suggestions. **Neither suggestion has a live connection yet.**

## Try a suggestion

1. Download the [store sample](../examples/store.html) and open it in your browser. [Get help opening it](EXAMPLES.md#try-the-store).
2. Open the dashboard page you want. For a separate page, select **Add page**. Enter **Returns** and select **Create page**.
3. Select **Add KPI**. Look under **New suggestions**.
4. Select **Add** beside **Returns awaiting refund**. The new widget shows **3 returns** on that page.
5. Select **Save a copy**. Open the new file to check your changes.

![New suggestions for Returns. Returns awaiting refund is ready to try. Average time to refund needs setup.](assets/kpi-picker.png)

**Ready to try** means you can see a checked example. **Needs setup** means something is missing. For **Average time to refund**, the result stays **Unknown** until the store can supply both times.

You can keep using the sample. To see real results, [ask AI to guide live setup](LIVE-DASHBOARD.md). Confirm what to count and check each connection together.

## When your app changes again

In a new chat, point the assistant to your private review folder and latest saved sample if it cannot find them. Share only files you may share.

- **New page or action** · The assistant checks what the app saves. If you already track the same result, it reuses that number.
- **Changed records** · The assistant identifies which numbers need a fresh check. Your other choices stay in place.
- **Removed page** · The assistant flags affected cards so you can decide what to keep.

To turn off these checks, say **“Stop checking my page changes.”** If you saved a reminder in the project, ask the assistant to remove it too. You can still say **“Update my dashboard”** at any time.

## When a number looks wrong

Say **“Check my dashboard. Do the June refunds match my report?”** The assistant checks the records it may read and explains any difference. A [refresh](DASHBOARD.md#read-a-result) loads the latest totals for numbers you already track.

[Start your first dashboard](BEGINNERS-GUIDE.md) · [Get help](HELP.md)
