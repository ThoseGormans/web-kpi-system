# Build a live dashboard with AI

[Web KPI System](../README.md) · [All guides](README.md) · [Try the sample](EXAMPLES.md#try-the-store)

**Live setup is optional.** Keep your editable sample for as long as you like. When you want a dashboard that reads your business records, open your project in Codex or Claude Code and say this.

> Help me build a live dashboard using my current setup.

## Start with what you have

Tell the assistant where you usually check a number. For example, “I check refunds on the Returns page.” You don’t need to know where the app stores the data.

The assistant checks the project files, reports and saved choices it can read. It asks one question at a time about anything it still needs.

> **Assistant** · You already sign in to your store. I can put the dashboard beside Orders and use the same refund records. Should only you see it?
>
> **Owner** · Yes. Show the latest numbers when I open it.

**You get a plan first.** It shows where the dashboard will run, who can see it, how often it will update and where each number comes from. If a choice is still open, the assistant explains what it needs.

## Try a plan without connecting anything

Open the [fictional store](EXAMPLES.md#try-the-store). Select **Set up live data**. For a quick preview, select **Next** three times and then **Review plan**. The sample stays offline.

Here’s a plan for a store with four widgets. The owner chose Vercel for the dashboard, Azure for three numbers and activity logs for one.

![Sample setup plan for Vercel. All four questions were reviewed. The four live connections still need verification.](assets/connection-plan.png)

**100% reviewed** means you reached the end of the setup questions. **0 of 4 verified** means all four connections still need a check.

<details>
<summary>Try the four-widget example</summary>

1. Reopen the original store sample. [Add the Returns awaiting refund widget](MAINTENANCE.md#try-a-suggestion).
2. Select **Set up live data**. Pick **Vercel** and select **Next**.
3. Keep **Only me**. Select **Next**. Keep **When I open the dashboard**. Select **Next**.
4. For **Main source**, choose **Microsoft Azure**. Open **Choose a different source for a KPI**. Set **Returns awaiting refund** to **Activity logs**.
5. Select **Review plan**. Open **Check each number** to see the choices.

</details>

## Ask the assistant to use your plan

For your own dashboard, select **Save setup plan**. Under **Build a live dashboard with AI**, copy the request into your assistant’s chat. Tell it where you saved the private file. You can also give your choices in chat.

![The sample offers a message to copy into chat after saving the plan. No records have been connected.](assets/live-ai.png)

## Connect one number first

1. **Confirm the rule.** For example, count each approved return still due a refund at the end of the month.
2. **Review the changes.** The assistant explains what it can reuse, what it needs to build and which records it needs permission to read. Approve the work you want. Use your usual sign-in screen. Keep passwords and access codes out of chat.
3. **Check the result.** Once the assistant builds the approved connection, refresh the private dashboard. Compare the total with the original report for the same store, period and filters. Check that only the intended people can see it.

For example, if the owner chooses two Returns widgets, the assistant could report this.

> **50% verified (1 of 2)** · Returns awaiting refund matches the store report. Average time to refund is still **Unknown** because the records lack payment times.

The assistant repeats the check for every chosen number. You decide separately when to publish.

[See all setup options](DASHBOARD.md#set-up-your-dashboard) · [Check a connection](IMPLEMENTATION.md#what-the-assistant-does) · [Find new widgets as your app changes](MAINTENANCE.md)
