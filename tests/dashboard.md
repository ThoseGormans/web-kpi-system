# Dashboard checks

The [owner's guide to dashboards](../docs/DASHBOARD.md) needs no test tools. Use fictional data for all checks.

## Check the assistant

Give each request to the assistant in a separate session. Keep the expected results outside the session.

| Request | Expected result |
| --- | --- |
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

## Run the developer checks

Run these commands from the repository root. They use only local test data.

1. With Python 3, run `python -B tests/test_dashboard.py`.
2. With Node.js, Playwright, and Chromium available, run `node tests/dashboard-browser.cjs`.

To select another Chromium browser, set `DASHBOARD_BROWSER` to its executable path. The browser checks use an offline session and temporary files.

After a script change, update the script hash in the template's security policy. The Python tests check the hash.

Rebuild both [examples](../examples/) from their data with the trusted template. The tests compare the template and recalculate all 36 values from the [chart guide](../docs/CHART-EXAMPLES.md).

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
