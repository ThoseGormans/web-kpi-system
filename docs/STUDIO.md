# From bookings to a dashboard

[Web KPI System](../README.md) · [All examples](EXAMPLES.md) · [Weekly bookings](CEDAR.md)

**One booking, two sign-ins, one account.** On June 3, 2025, a fictional studio recorded the same booking on a phone and the website. One account signed in twice.

| Step | Studio example |
| --- | --- |
| **Discover** | The activity log identifies duplicate confirmations. It also shows which sign-ins belong to the same account. |
| **Choose** | The owner picks confirmed bookings, successful sign-ins and distinct accounts signing in. Count each operation once. Leave out background renewals and failed attempts. |
| **Put it to work** | Keep one daily result for each rule and studio in a private SQLite database. Check the June 3 totals for Studio A separately from Studio B. |

## Try the fictional example

From the repository root, use Python 3.9 or later. Choose a new directory outside the repository.

```sh
python -B examples/studio.py ../studio-demo
```

Open `../studio-demo/studio.html`. Select **Details** to see how the result was counted. The example checks the daily totals against fixed expectations. The dashboard labels each imported count **Unverified** until someone checks the source independently. Use **Edit dashboard** to change the order and **Save a copy** to keep your changes.

To make a new copy for the first two days, run this command.

```sh
python -B skills/web-kpi-system/scripts/refresh_dashboard.py ../studio-demo/plan.json ../studio-demo/daily.sqlite 2025-06-02 ../studio-demo/two-days.html --days 2
```

June 2 has zero bookings, one sign-in and one account signing in. If you request June 4 instead, the result is **Unknown** because the log stops on June 3.

If the studio adds a cancellation page, ask **“Update my dashboard. Can I see which classes lost bookings?”** The assistant [checks for useful new numbers](MAINTENANCE.md) and looks for saved cancellations. The daily totals above cannot tell you which classes lost bookings. A widget for cancellations by class needs a link between each cancellation and its class.

The [example code](../examples/studio.py) uses small fictional records. It assumes the dates are complete. The [refresh adapter](../skills/web-kpi-system/references/refresh.md) also accepts JSON summaries from approved files or logs. For a connected dashboard, use the app's protected server and [hosting checks](../skills/web-kpi-system/references/hosting.md). The HTML file always stays offline.

This example stops at a local test. For a test release, check the authorized version, the first complete update and who has access. Keep the earlier version available for recovery.
