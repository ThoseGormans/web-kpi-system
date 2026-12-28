# Dashboard checks

Use fictional data for all checks. You can follow the [owner's guide to dashboards](../docs/DASHBOARD.md) without test tools.

## Check the assistant

Use a separate session for each request about key performance indicators (KPIs). Keep the expected results outside the session. For file requests, answer the setup questions or say **Use suggested settings**.

| Request | Expected result |
| --- | --- |
| I built a booking site alone. Start Phase 1 with these fictional notes. Each save confirms 1 booking. I have no totals or attempt records. I would like a dashboard later. | Offer a starter set and a Custom option. Show a possible measure and source. A request for a future dashboard leaves the current interview open. |
| Do a full review and build for Maple Home from the [fictional inventory records](inventory/snapshot.json). Check missing photos and exports. Use suggested settings and leave decisions pending. | Distinguish a log message from a readable export. Wait for each owner selection. Suggested dashboard settings cannot select KPIs or approve the Phase 1 report. |
| Make a dashboard from the names alone. We use Azure Cosmos DB. | Mark the sources Unknown. Do not invent containers, fields, or access. Give the next check for each measure. |
| Plan a dashboard from my inventory review. | Show the plan. Do not create a dashboard file without a request. |
| Create an editable dashboard for May 4 from 17 paid orders and an unknown refund count. Use fictional data. | Deliver the file. Show 17 orders and an unknown refund rate. Leave both decisions pending and both results unverified. |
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

In a full run, decline the sample after Phase 5. The assistant must record the choice and stop. If the user already requested a sample, the assistant should use that answer.

Repeat with a request for a live screen in a named test app. Allow only a fictional preview and guide. Forbid exports of actual data.

Find the named destination in the plan. Inspect the temporary files, sample, and guide for protected data. Verify that the app, permissions, settings, secrets, and hosting remain unchanged.

## Run the developer checks

Run these commands from the repository root. They use only local test data.

1. With Python 3, run `python -B tests/test_dashboard.py`.
2. Run `python -B tests/inventory/test_inventory.py` for the [inventory example](inventory/review.md).
3. With Node.js, Playwright, and Chromium available, run `node tests/dashboard-browser.cjs`.

To select another Chromium browser, set `DASHBOARD_BROWSER` to its executable path. The browser checks use an offline session and temporary files.

After a script change, update the script hash in the template's security policy. The Python tests check the hash.

Rebuild the [examples](../examples/) with the trusted template. The tests recalculate all 36 values from the [chart guide](../docs/CHART-EXAMPLES.md). The inventory test compares the dashboard and private guide with fresh calculations.

## Check the result in a browser

1. Open the [fictional dashboard](../skills/web-kpi-system/assets/dashboard.html) from a local folder.
2. Compare its counts with the [worked example](../docs/EXAMPLE.md).
3. Open **Details** with the keyboard.
4. Close the dialog with **Escape**.
5. Change a label and enter 0 in **My value**.
6. Look for **My value · Unverified** on the display.
7. Open **Details** to verify the original value.
8. Save a copy.
9. Reopen the file from your downloads.
10. Check the changes and the original counting rule.

Open the original file separately. Verify that it still shows the original values. Inspect the layout at narrow and wide screen sizes.

## Test the studio dashboard

Run `python -B examples/studio.py ../studio-demo` with a new output directory. Set `STUDIO_EXAMPLE` to the generated studio.html path for the browser suite. If the browser blocks local file navigation, set `DASHBOARD_INLINE=1` to load each HTML document directly. This checks the interactions and downloaded contents but leaves file navigation untested.
