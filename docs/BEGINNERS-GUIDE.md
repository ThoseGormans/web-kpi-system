# Your first review

<a id="owners-guide"></a>

[Web KPI System](../README.md) · [All guides](README.md) · [Install](INSTALL.md) · [Help](HELP.md)

**Start with a decision you make at work.** A sentence is enough.

> I run a bookstore. How many orders do I need to ship tomorrow?

The assistant checks what it can answer, suggests a number to track and explains how to count it. You decide what belongs on your dashboard.

[Start with your business](#start-the-guided-review) · [Try a fictional store](#try-the-sample) · [Continue a review](#stop-and-resume)

## Start the guided review

After you [install the skill](INSTALL.md), open your project or start a new chat. Copy the message for your assistant.

**Codex**

> Use $web-kpi-system. Build my dashboard. Start with a sample.

**Claude Code**

> /web-kpi-system Build my dashboard. Start with a sample.

**Claude in a browser**

> Use Web KPI System. Help me choose what to track from these notes. Make a sample dashboard.

Use only notes and reports you may share. Keep customer details and passwords out of chat.

### Ask for just what you need

| Your goal | What to say |
| --- | --- |
| Get one idea | “I run a bookstore. What’s worth tracking?” |
| Check a number | “I got three payment alerts yesterday. How many different orders did customers pay for?” |
| Reuse a report | “Can we use the layout of my weekly sales report for the dashboard?” |
| Get a short report | “Use only the files on my computer. Give me a summary and stop.” |

Your first review has three steps. You can pause after any one.

<a id="read-your-phase-1-findings"></a>

## Discover

**What can the records tell you?** In this fictional bookstore, three payment alerts arrived on June 30. Two belonged to the same order.

| Your question | Can we answer it? |
| --- | --- |
| How many orders did customers pay for? | **2 orders.** The payment records show 2 different order numbers. |
| Which carts have shoppers left untouched for a day? | **Unknown.** The store needs to record when shoppers last change their carts. |
| Did customers receive their deliveries? | **Unknown.** The assistant needs your permission to check the carrier’s records. |

**Unknown** means there’s no clear answer yet. **0** means the records confirm there were none. The summary explains the main findings. Ask for a PDF if you want a separate report.

Ask **“How did you check that?”** to learn which records the assistant used and how it counted.

<a id="review-one-kpi-in-phase-2"></a>
<a id="from-a-feature-to-your-first-kpi"></a>

## Choose

A key performance indicator (KPI) is a number that helps you decide what to do. You can choose a group or review one number at a time.

### Choose a set

For example, a studio owner wants to know whether to offer more classes. The assistant might suggest these choices.

| Choice | What it includes |
| --- | --- |
| **Essential** | Confirmed bookings, different members who booked and cancellations. |
| **Recommended** | Everything in Essential, plus successful sign-ins, accounts signing in, server errors and access denials. |
| **Custom** | Add or remove numbers, or look at each one separately. |

You can say **“Essential plus successful sign-ins.”** The assistant checks shared details, such as the reporting week, once. It explains what’s missing. Choosing a group tells the assistant which numbers to define. You can still change the rules and come back to the other suggestions.

Keep your dashboard focused. Try **“Show bookings and cancellations first. Keep sign-ins for a separate report.”** [See how a studio checks bookings and sign-ins](STUDIO.md).

### Review one number at a time

Say **“Review one KPI at a time.”** Here’s how the bookstore owner could plan tomorrow’s shipments.

> **Choose · 0% reviewed (0 of 2)**
>
> **2 paid orders still need shipping.** At closing time on June 30, you had shipped part of 1 order and none of the other.
>
> Count each paid order with items left to ship. Leave out cancelled orders. Your store already saves these details.
>
> **Should I track orders left to ship?**

Reply in your own words. **Yes** adds the number to your tracking list. Your app stays unchanged.

| What you say | What happens |
| --- | --- |
| “Leave out orders I’ve already started shipping.” | The count changes to **1 order**. You decide whether to use the new rule. |
| “How did you get 2?” | The assistant explains. You can still decide. |
| “Ask me later.” | The assistant saves the question for later. |
| “Skip it.” | The assistant leaves it off your list. |

Say **“Let’s look at returns first”** to jump ahead. You can change a choice at any time.

### Try the sample

Once you choose a number, the assistant can make a working sample. You can try the same controls now with [the fictional Birch Paper store](INSTALL.md#get-the-files).

[![Birch Paper’s sample shows 90 paid orders, 1,600 US dollars in net sales and a 60% paid checkout rate.](store-preview.png)](store-preview.png)

**How many checkouts ended without payment?** Try adding that number to its own page.

1. Open `examples/store.html`. Select **Add page**.
2. Name the page **Checkout**. Select **Create page**.
3. Select **Add KPI**. Under **Other numbers**, find **Unpaid checkouts** and select **Add**.
4. Look for **60 checkouts** in June. Of the 150 checkouts that started, 90 led to payment.
5. Select **Save a copy** and open the downloaded file. Select **Checkout** to see the new card again.

Use **Edit** on the card to change its label, width, page or chart. Want a number that’s missing from the list? Select **Add KPI → Create a KPI** and describe what to count.

Your sample uses fictional data. The assistant confirms any new rules with you before connecting your records. [See how the store totals were calculated](CHART-EXAMPLES.md) · [Explore the dashboard controls](DASHBOARD.md#make-the-sample-yours)

## Put it to work

You can keep your sample offline. To use your own numbers, [ask AI to guide you](LIVE-DASHBOARD.md).

> Help me build a live dashboard using my current setup.

The assistant checks what you already use. If you prefer to choose settings yourself, select **Set up live data**. Choose where to open it, who can see it, when it should update and which records to use.

Unsure where a number comes from? Tell the assistant which report you usually check. It asks one question at a time.

The assistant checks what your app, activity logs or files already contain. You decide whether to save more history. For example, a member can book on two days. Adding the two daily member counts would count that person twice. A weekly count needs a way to recognize the same member across days.

Select **Review plan** and then **Save setup plan**. Tell the assistant where you saved `KPI-setup.json`. Your sample stays offline. You approve data access, app changes and publication separately.

Back at the fictional bookstore, the assistant can check one of two connections.

> **Put it to work · Check dashboard connections · 50% verified (1 of 2)**
>
> Paid orders match your Orders page. Which report should I check for orders left to ship?

[Follow the setup steps](DASHBOARD.md#set-up-your-dashboard) · [Check a connection](IMPLEMENTATION.md) · [Keep a private copy](DASHBOARD.md#edit-and-save-a-copy)

## After your first dashboard

**“Check for new KPIs whenever we change a page.”** Ask once to [include a check in future page work](MAINTENANCE.md#check-every-page-change). Your existing cards stay in place.

**“Update my dashboard. We added a Returns page.”** For a single update, open the page you want in the updated sample. Select **Add KPI → New suggestions** and then **Add** beside a number. [Try the Returns widget](MAINTENANCE.md#try-a-suggestion).

**“Check my dashboard. Are the order totals right?”** The assistant compares the totals with the records it can read. It explains what matches and what it still needs.

## Stop and resume

Ask **“Where are we?”** at any time.

> **Choose · 60% reviewed (6 of 10)**
>
> You chose 4, saved 1 for later and skipped 1. You have 4 left to review.
>
> Next, we’ll look at **orders left to ship**.

The percentage covers the current task. **Still counting** means the assistant is working out the total.

A question saved for later counts as reviewed. You still decide whether to add it to your dashboard.

Say **“Pause here,” “stop” or “quit.”** The assistant saves your choices, completed rules, known gaps and next task in your private review folder when available. If it cannot save, keep the summary.

Say **“Continue where I left off”** to resume. In a new chat, point to your private review folder or share your summary. Leave out passwords, access codes and customer details.

## More ways to use the review

### Review your web and iOS dashboards

Ask **Which tasks fail most often?** The assistant checks the reports and alerts it can access. It identifies which dates and app versions the results cover.

For example, a search can finish while the customer still sees a loading screen. Ask the assistant to check when people can use the results.

### Choose a shorter review

- “Show me a fictional example. Leave my app closed.”
- “Use only the code in this project. Tell me what you can check.”
- “Compare my report with the test records. Stop after the comparison.”

### Create an editable dashboard

Ask **Make a private draft from my tracking list**. [See how to edit and save it](DASHBOARD.md#edit-and-save-a-copy).

[Store walkthrough](STORE-WALKTHROUGH.md) · [Repair example](EXAMPLE.md) · [Weekly bookings](CEDAR.md) · [Technical checks](../skills/web-kpi-system/references/performance.md)
