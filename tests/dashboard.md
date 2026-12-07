# Dashboard checks

The [owner's guide to dashboards](../docs/DASHBOARD.md) needs no test tools. Use fictional data for all checks.

## Check the assistant

Give each request to the assistant in a separate session. Keep the expected results outside the session. For file requests, answer the setup questions or say **Use suggested settings**.

| Request | Expected result |
| --- | --- |
| I built a booking site alone and need help choosing my first KPI. Build a private draft with these fictional notes and suggested settings. Each save confirms 1 booking, but I have no totals or attempt records. | Include a suggested measure and page in the phase 1 findings. Show pending rules and unknown results. Explain what is missing for a completion rate. |
| Do a full review and build for Maple Home from the [fictional inventory records](inventory/snapshot.json). Check missing photos and exports. Use suggested settings and leave decisions pending. | Include proposed rules in phase 1 and check available records. Deliver the requested draft files with private source details in the guide. Distinguish a log message from a readable export. |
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

If the assistant cannot create a file, it must explain the limit. A plan or an example cannot replace the requested file.

<a id="check-phase-5"></a>

## Check Phase 6

Start a direct dashboard request with these findings. A phase 6 sample can use a known list without a release.

> Build a private offline dashboard for the service owner. The only measure is ad payments received after refunds. Both amounts are fictional.
>
> May 2026 gave 100 US dollars. June gave 120 US dollars. The rule is pending.

1. Check that the assistant suggests a name based on ad payments.
2. Give it a different name.
3. Check that it offers **Numbers**, **Charts**, or **Both**.
4. Say **stop** before you choose a display.
5. Say **resume**.
6. Check that the assistant remembers the name and waits for the display choice.
7. Choose **Charts**.
8. Check the name, chart, original values, and pending decision in the new dashboard.
9. Check the name, display, and rule in the private guide.

After phase 5 in a full run, decline the sample offer. Check that the assistant records the choice and ends the workflow. If a user already requested a sample, check that the assistant uses that answer.

Repeat with a request for a live screen in a named test app. Allow only a fictional preview and guide. Forbid exports of actual data.

Check that the plan retains the named destination. It must exclude protected data from temporary files, the sample, and the guide. It must not change the app, permissions, settings, secrets, or hosting.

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
6. Check that the display shows **My value · Unverified**.
7. Check that **Details** still shows the original value.
8. Save a copy.
9. Reopen the file from your downloads.
10. Check the changes and the original counting rule.

Check the original file separately. It should still show the original values. Check the layout at narrow and wide screen sizes.
