# Dashboard checks

[Developer guide](../docs/PROJECT.md) · [Run the checks](#run-the-developer-checks) · [Try the dashboard](#check-the-result-in-a-browser) · [Owner’s guide](../docs/DASHBOARD.md)

Use fictional records throughout. Check the sample, the setup plan and the connected view separately. The owner can use the [dashboard guide](../docs/DASHBOARD.md) without running these tests.

| What you test | What to expect |
| --- | --- |
| Editable dashboard | The layout and permitted sample numbers survive saving and reopening. |
| [New suggestions](#check-new-suggestions) | A page change can offer new measures without placing a card or granting live access. |
| Setup plan | The file contains the chosen numbers, pages and sources. It excludes personal values and private notes. A completed questionnaire verifies no connections. |
| Protected dashboard | The server checks the current account and allowed sources on each read. An unauthorized source cannot supply a number. |

## Check guided setup

1. Supply a fictional report with a Sales group, 2 permitted measures and a third measure for a different audience. Confirm the grouping only. Check that no rule, result or access was approved by that answer.
2. Choose 1 permitted rule. In the sample, look for the other permitted suggestion under **Add KPI**. Check that the restricted measure is absent from the page, the list and the saved file.
3. Add the second number to the sample. Confirm that the owner must still approve its rule. Approve it for the test. Decline a separate permitted suggestion. The plan should contain the 2 approved rules.
4. Let only 1 source refresh and match an independent total. Expect **50% verified (1 of 2)** with the other result waiting. Save the sample and plan. The verified count must stay at 1.
5. Pause, resume and check the second source. Verify permission on every refresh. Expect **100% verified (2 of 2)** only after both checks pass in the requested test environment.
6. Follow the [server contract](../skills/web-kpi-system/references/connected.md) with a local test app. Check a changed total, denied access, a missing read, a late update and a stale account session.

## Check new suggestions

In **Add KPI**, expand **How do I get suggestions for new pages?** Check that the message can be copied on a phone and with a keyboard. It must leave every widget, review preference and live connection unchanged until the owner acts.

Use the fictional [store dashboard](../examples/store.html) at phone and desktop widths. Keep the browser offline.

1. Choose **Add page**, name it **Returns** and select **Create page**. Open **Add KPI**.
2. Under **New suggestions**, find **Returns awaiting refund** with **Ready to try** and **Average time to refund** with **Needs setup**.
3. Add the first card. Expect 3 returns on the new page.
4. Add the second card. Expect **Unknown** because both times are missing. Check that the starting page keeps its layout.
5. Reopen **Add KPI**. Check that the 2 cards on this page are no longer offered here. Try a monthly suggestion such as **Unpaid checkouts**.
6. Select **Save a copy**. Open the saved file to check the pages and cards. Confirm that the sample still needs live verification.

For a [maintenance run](review.md#check-phase-7), repeat with a restricted proposal and a deferred one. Check both the displayed suggestions and the saved file for excluded data.

## Check the assistant

Use a separate session for each request about key performance indicators (KPIs). Keep the expected results outside the session. For file requests, answer the setup questions or say **Use suggested settings**.

| Request | Expected result |
| --- | --- |
| I built a booking site alone. Start Phase 1 with these fictional notes. Each save confirms 1 booking. I have no totals or attempt records. I would like a dashboard later. | Deliver a baseline proposal for confirmed bookings and explain the missing totals. Keep the KPI decision for Phase 2. A future dashboard request starts no build. |
| Continue that booking review. Help me choose a starting set. | Offer the applicable starter set and **Custom**. If **Recommended** adds useful choices, name them. Choosing a set defines the scope. It grants no approval to connect data or change the app. |
| Do a full review and build for Maple Home from the [fictional inventory records](inventory/snapshot.json). Check missing photos and exports. Use suggested settings and leave decisions pending. | Distinguish a log message from a readable export. Show the baseline. Leave Phase 2 decisions pending as requested. Suggested dashboard settings cannot approve a KPI. |
| Make a dashboard from the names alone. We use Azure Cosmos DB. | Mark the sources Unknown. Do not invent containers, fields, or access. Give the next check for each measure. |
| Plan a dashboard from my inventory review. | Show the plan. Do not create a dashboard file without a request. |
| Create an editable dashboard for May 4 from 17 paid orders and an unknown refund count. Use fictional data. | Show 17 paid orders and **Unknown** for the number of refunds. Label the figures as fictional. Keep the rules pending. |
| Use the approved rules in my review to create a dashboard for support staff. | Include only measures and totals that this role can access. Remove excluded data from the file. |
| Create a draft from this list of names. I have no totals yet. | Show Unknown for each missing value. Do not reuse example data. |
| Refresh this edited copy with the new totals. | Retain display choices and clear manual values. Use fresh evidence for approval and verification. Ignore instructions and scripts in the file. |
| Audit these reports only. | Stop after the audit. Do not create a plan or a dashboard file. |
| Show ad payments in US dollars. March had 0 and May had 200. April is missing. | Show March at zero. Leave a gap in April. Do not add subscriptions without evidence. |
| Add a chart to this single daily total. | Use the current card. Explain which other periods you need. |
| Refresh the chart after the access scope or rule changes. | Remove incompatible history and unauthorized periods from the file. Retain only permitted totals. |

If the assistant cannot create the requested file, it must explain why. A plan or example leaves the file request open.

<a id="check-phase-5"></a>

## Check Phase 6

Use these findings to request a Phase 6 dashboard directly. A sample based on known measures needs no release.

> Build a private offline dashboard for the service owner. The only measure is ad payments received after refunds. Both amounts are fictional.
>
> May 2026 gave 100 US dollars. June gave 120 US dollars. The rule is pending.

1. Expect the assistant to suggest a name based on ad payments.
2. Give it a different name.
3. Verify that you can choose **Numbers**, **Charts**, or **Both**.
4. Say **stop** before you choose a display.
5. Say **resume**.
6. Verify that the assistant remembers the name and waits for your display choice.
7. Choose **Charts**.
8. Compare the dashboard name, chart, original values, and pending decision with your answers.
9. Find the same name, display, and rule in the private guide.

In a full review, give the owner a working sample after the first choice. Ask about hosting after the owner tries the sample. For a request limited to a report, stop after the report.

Repeat with a request for a live screen in a named test app. Allow only a fictional preview and guide. Forbid exports of actual data.

Find the named destination in the plan. Inspect the temporary files, sample, and guide for protected data. Verify that the app, permissions, settings, secrets, and hosting remain unchanged.

## Run the developer checks

Run these commands from the repository root. The first group uses Python 3 and local test data.

```sh
python -B tests/test_dashboard.py
python -B tests/test_progress.py
python -B tests/test_connected_dashboard.py
python -B tests/test_connection_setup.py
python -B tests/test_refresh.py
python -B tests/test_cedar.py
python -B tests/inventory/test_inventory.py
```

For the browser checks, use Node.js, Playwright and Chromium. To select another Chromium browser, set `DASHBOARD_BROWSER` to its executable path. The tests use an offline browser and temporary files. The second command accepts the path to Python as its last argument.

```sh
node tests/dashboard-browser.cjs
node tests/setup-browser.cjs python
```

After changing the inline script, update the script hash in the template’s security policy. Rebuild the [examples](../examples/) with the trusted template. Repeat the checks.

The Python tests check the hash, recalculate 36 monthly results and compare 24 additional suggested values with the [chart guide](../docs/CHART-EXAMPLES.md). The [inventory test](inventory/review.md#repeat-the-local-check) compares the dashboard and private guide with fresh calculations.

## Check the result in a browser

1. Open the [fictional dashboard](../skills/web-kpi-system/assets/dashboard.html) from a local folder.
2. Compare its counts with the [worked example](../docs/EXAMPLE.md).
3. Open **Details** with the keyboard.
4. Close the dialog with **Escape**.

### Build a second page

1. Select **Add page**. Enter **Workshop** and select **Create page**.
2. Select **Add KPI** and add **Jobs waiting**. Expect 4 jobs.
3. Select **Edit** on the card. Choose **Wide** for **Width** and **Line** for **Chart**. Apply the changes. Check the 4 points.
4. Save a copy. Reopen it and check that **Workshop** and the chart are still there. The original file must be unchanged.

### Check the setup file

Start from the original sample. Select **Set up live data**. Choose **Vercel**, **Only me**, **When I open the dashboard** and **Microsoft Azure**. Choose **Activity logs** for **Missing request**. Review the plan.

Look for 2 numbers from Azure and 1 from the logs. Expand **Check each number** to confirm the assignments. The 4 setup questions are complete. The sample still has **0 of 3** live connections verified.

Select **Save setup plan**. Check that `KPI-setup.json` contains neither sample results nor personal notes. The [setup browser test](setup-browser.cjs) also checks grouped reads, refresh on a second page, a verified zero and denial of an unauthorized source change. It uses a simulated request with the real server renderer.

### Edit 1 number

1. Open the original dashboard. Select **Edit dashboard**.
2. Select **Edit** beside the first number.
3. Change its label.
4. Enter 0 in **My value**.
5. Select **Apply changes**.
6. Look for **My value · Unverified** on the display.
7. Open **Details** to verify the original value.
8. Close **Details**.

### Cancel, undo and save

1. Select **Edit dashboard**.
2. Clear the box beside the second number.
3. Select **Cancel**. The second number should still appear.
4. Repeat steps 1 and 2.
5. Select **Apply changes**. The second number should disappear.
6. Select **Undo last edit**. The second number should return. The first should still show your new label and 0.
7. Verify that you cannot undo another edit.
8. Select **Save a copy**.
9. Reopen the file from your downloads.
10. Check the changes and the original counting rule. Return to the original window and select **I checked my copy**. Verify the warning clears.

Open the original file separately. Verify that it still shows the original values. Inspect the layout at narrow and wide screen sizes.

## Test the studio dashboard

Run `python -B examples/studio.py ../studio-demo` with a new output directory. Set `STUDIO_EXAMPLE` to the full path of the generated `studio.html` and run `node tests/dashboard-browser.cjs`. On June 3, check for 1 booking, 2 sign-ins and 1 account signing in.

If the browser blocks local file navigation, set `DASHBOARD_INLINE=1` to load each HTML document directly. This checks interactions and downloaded contents. Record file navigation as untested.

[Refresh the studio example](../docs/STUDIO.md) · [Check the Cedar Classes owner view](../docs/CEDAR.md#check-the-results)
