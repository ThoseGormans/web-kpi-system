# Help and troubleshooting

[Web KPI System](../README.md) · [Installation](INSTALL.md) · [Owner’s guide](BEGINNERS-GUIDE.md) · [Dashboard guide](DASHBOARD.md)

## Can I check a key performance indicator (KPI) without signing in?

Yes. Use the code, reports, or screen images you have permission to share. The assistant marks unseen screens and results as **Unverified**.

> Audit the checkout code only. Tell me which results need a screen check. Do not open the store.

If you need to sign in, use the project’s secure browser procedure. Never paste a password, session token, or verification code into the conversation.

An existing session shows what the current user can see. A simulated sign-in cannot verify the real sign-in provider.

## Why does the report show Unknown instead of 0?

A count of **0** means the records confirm that nothing met the counting rule. **Unknown** means the evidence does not establish the answer.

| What the records show | Photo coverage |
| --- | --- |
| 8 eligible items. None has a saved photo. | 0 of 8 items (0%) |
| No eligible items. | No eligible items. The percentage is undefined. |
| 8 eligible items. The photo records are unavailable. | Data unavailable. The percentage is unknown. |

If a panel still shows **Loading**, bring it into view. Check it again after loading finishes.

## Why do the website and app show different totals?

The reports can use the same label for different rules. For example, 2 presses of **Save** can produce 1 saved record.

1. Check the selected account, role, filters, time zone, and reporting period.
2. Compare the update times and application versions.
3. Ask the assistant to calculate each result from the same source data.

Keep both definitions visible until you know why the results differ. See the [worked example](EXAMPLE.md).

## What if my app supports several tasks?

Use the [starting lists](../skills/web-kpi-system/references/selection.md) for the tasks that apply. A parts store can track paid orders and completed repair visits separately. Payment alone cannot confirm a completed repair.

If no list fits, describe the decision you need to make. Identify the record that confirms the result, if you know it.

## Why did I receive a plan without a dashboard file?

The file is optional. Ask the assistant to [create an editable dashboard](BEGINNERS-GUIDE.md#create-an-editable-dashboard).

If the assistant cannot create the file, it must say so. Ask for the KPI list in the conversation. If permitted, give the list to an assistant that can create files.

## Why did my dashboard edits disappear?

**Apply changes** updates only the open page. If you close or reload the page before you save a copy, you lose your changes.

**Save a copy** downloads `KPI-dashboard.html`. Open the most recent download to see your saved changes.

If the download fails, leave the original window open. Select **Save a copy** again. Select **I checked my copy** only after you verify the download.

## Does a number I enter replace the reviewed result?

No. A number you enter in **My value** remains unverified. **Details** keeps the original source, counting rule, check result, and approval status.

## Why is my chart missing?

Open **Details** to check the periods. A chart needs 2 to 12 comparable periods. The [chart examples](CHART-EXAMPLES.md) show 6 months.

If the file has comparable results, check these settings.

1. Select **Edit dashboard**.
2. Clear **My value** for this measure.
3. Under **Chart**, select **Bars** or **Line**.
4. Select **Apply changes**.

**My value** hides the chart until you clear the field. **None** hides the chart but keeps every period. A blank period in the chart means the value is unavailable.

## Can I hide a KPI to keep it private?

No. Your download includes hidden measures and values for every period. Share it only with people who have permission to see all the data in the file.

## Can I exclude public searches?

Yes. Say **Use local evidence only**.

When you permit public research, the assistant uses generic search terms. It records the source and date. An external example cannot establish what your project tracks or set an approved target.

## Why does the report say “STE conformance unverified”?

The [language guide](../skills/web-kpi-system/references/language.md) uses ASD-STE100 Simplified Technical English (STE), Issue 9. The message means that some language checks remain incomplete. It does not change the KPI verification result.

Ask which checks remain open. Sentence length alone cannot confirm that the words have approved meanings.

## How do I report a problem safely?

Keep project reports and screenshots private. Use fictional records to show the problem.

1. Name the assistant, skill version, and review mode.
2. Give the shortest prompt that reproduces the problem.
3. Show the expected result and the actual result.
4. Remove credentials, private links, and personal data.
5. Send the example to the project maintainer through an approved channel.

If you suspect a security issue, contact the maintainer privately. Do not post sensitive details in a public issue.
