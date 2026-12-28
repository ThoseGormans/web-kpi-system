# From bookings to a dashboard

A fictional studio owner wants to know how many bookings finished and how often members signed in. The same booking can appear on a phone and the website.

| Phase | Studio example |
| --- | --- |
| Discover | The owner chooses confirmed bookings, successful sign-ins and distinct accounts signing in. |
| Design | Reuse the service log. Keep one daily result for each rule and studio in a private SQLite database. |
| Implement | Count each confirmed operation once. Skip background renewals and failed attempts. |
| Validate | On June 3 the owner expects 1 booking, 2 sign-ins and 1 account signing in. Check the other studio separately. |
| Release | The example stops at a local test. For a real test release, verify the authorized version, first complete update and access. Keep the previous reader available for recovery. |
| Dashboard | Show bookings first, with sign-in activity beside them. Change the order in Edit dashboard and save a copy. |

## Try the fictional example

From the repository root, use Python 3.9 or later. Choose a new directory outside the repository.

```sh
python -B examples/studio.py ../studio-demo
```

Open `../studio-demo/studio.html`. Select **Details** to see how the result was counted. The example checks the three daily totals against fixed expectations. The dashboard labels each imported count **Unverified** until someone checks the source independently.

To make a new copy for the first two days, run this command.

```sh
python -B skills/web-kpi-system/scripts/refresh_dashboard.py ../studio-demo/plan.json ../studio-demo/daily.sqlite 2025-06-02 ../studio-demo/two-days.html --days 2
```

June 2 has zero bookings, one sign-in and one account signing in. If you request June 4 instead, the result is **Unknown** because the log stops on June 3.

The [example code](../examples/studio.py) uses small fictional records. It assumes the dates are complete. The [refresh adapter](../skills/web-kpi-system/references/refresh.md) also accepts JSON summaries from approved files or logs. For a connected dashboard, use the app's protected server and [hosting checks](../skills/web-kpi-system/references/hosting.md). The HTML file always stays offline.
