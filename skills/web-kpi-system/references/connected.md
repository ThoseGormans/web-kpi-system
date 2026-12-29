# App integration for a connected dashboard

Use the host application's protected server route and existing interface where possible. The owner chooses records, audience and update timing. The assistant handles code and checks. Follow the [access and release guide](hosting.md).

| Starting point | Python 3 integration |
| --- | --- |
| The app already defines the dashboard | Use [`render_connected`](#server-contract) for current totals on open or refresh. |
| The owner saved `KPI-setup.json` | Review the plan. Use [`render_setup`](#use-a-saved-setup-plan) to apply permitted layout choices and group source reads. |
| An approved report supplies totals over HTTPS | Bind [`https_reader`](#use-an-existing-https-report) to its fixed server address. |

Keep [maintenance proposals](phase-7.md#update-the-sample) in the editable sample. Add a live measure only after confirming its rule, permitted audience and source. Recheck dependent results when a source changes.

## Server contract

Use [connected_dashboard.py](../scripts/connected_dashboard.py), [build_dashboard.py](../scripts/build_dashboard.py) and the trusted [template](../assets/dashboard.html) together. Keep the same relative paths. Add the scripts folder to the host's import path. Use the following calls in the authorized GET handler.

```python
from connected_dashboard import render_connected

body, headers = render_connected(signed_in_user, authorized_plan, read_totals)
```

Return the bytes with all returned headers. Keep the host's own protections. Deny unauthorized requests with no results. Catch permission errors as access denials. Treat invalid inputs or provider errors as unavailable. Use generic error responses. Do not send exceptions to the browser or log private values. Disable shared caching, including service worker caches. Never take the viewer, plan, account, source, template or callback from a request parameter.

- `authorized_plan(viewer)` rechecks the current session, audience, account and measure permissions on each request. Return None to deny. Otherwise return the server's private account key (nonempty string) and a safe display plan. Keep the private key out of display fields.
- Use the [dashboard data fields](dashboard.md#prepare-the-file) with one current entry per permitted, selected measure. Set approval to Approved or Kept. Include only rule metadata and optional display labels. Use `display="numbers"`. Omit values, checks, history, hidden flags, notes and personal edits. Treat `asOf` as the required reporting cutoff. Derive it independently of the last successful read.
- `read_totals(viewer, account, keys)` reads just the requested pairs of ID and version. Enforce the same permissions and account on every query. Bind the trusted rule, period, time zone, reporting cutoff and filters. Return a dictionary keyed by the pairs. Omit a missing result. Never substitute demo records.
- Each result contains the private `account`, exact `period`, `unit`, covered cutoff `asOf`, last successful `updated` time in UTC and `value`. Use numeric text or a dashboard status. Mark overdue results **Late data**. Use **Unknown** for incomplete evidence. Include a plain `meaning` about this result and, when available, an independent `comparison` for this same scope, rule and time. Never copy the first result into the comparison.

One fictional return value for a permitted test account follows.

```python
{("O1", "1"): dict(account=account, period="June 30", unit="orders",
                   asOf="July 1, 00:00 UTC", updated="2026-07-01T00:04:00Z",
                   value="2", comparison="2",
                   meaning="One order had 2 confirmations. It counts once.")}
```

The view shows the share of numbers that match independent comparisons. This is separate from setup progress. A test page never marks the owner's connections verified. Follow the [handoff checks](phase-6.md#verify-and-hand-over) and record them separately. The renderer has no storage, scheduler, sign-in system or provider credentials. A host that needs background updates or history must use its authorized services.

## Use a saved setup plan

**Save setup plan** produces `KPI-setup.json` in the `web-kpi-setup-v1` format. This file contains display settings and source choices. The host controls access. The plan omits manual values, totals, notes and history. Treat its labels and page names as untrusted private text.

1. Review the file with the owner. Check each label, page, rule version, data source and audience.
2. Resolve **Help me decide** and **I’m not sure** choices. Confirm the app, account, environment and reporting cutoff.
3. With authorization, save the reviewed settings with that account on the server. Obtain separate permission to change access, connect sources or publish.
4. Use [connection_setup.py](../scripts/connection_setup.py) with the protected route above. Supply the saved file as JSON bytes.
5. Bind each approved number to a server read. Reuse the same reader for numbers from one report.
6. Check each number against a separate permitted report for the same account and period.

The following example uses a Vercel host, Azure totals and a log summary. All service names and identifiers are examples. Supply the app's own `authorized_plan`, `read_jobs` and `read_log_totals` functions.

```python
from connection_setup import render_setup

def sources(viewer, account):
    if not may_read_jobs_and_logs(viewer, account):
        return {}
    # Each reader must also enforce this user's permissions for each query.
    return {
        ("W2", "1", "azure"): read_jobs,
        ("W1", "1", "azure"): read_jobs,
        ("S1", "1", "logs"): read_log_totals,
    }

body, headers = render_setup(
    signed_in_user, authorized_plan, saved_setup_bytes, sources,
    approved={"host": "vercel", "access": "me", "refresh": "open"},
)
```

Set `approved` from a separate server decision for this account. Never copy approval from the submitted file. Recheck the actual role, account and measure permissions in `authorized_plan` on every request.

- The host can be the existing app, Azure, Google Cloud, Vercel or another approved host. For **Another private site**, record the exact destination privately.
- For **Only me**, enforce the approved owner's identity. For **My authorized team**, enforce the approved membership and role.
- For **Once a day**, use the daily job in the app and read its latest permitted totals. For **When I open the dashboard**, read when the page opens or refreshes. A saved preference creates no schedule.
- Use the app's permitted server calls for Azure, Google Cloud, Vercel, reports and logs. Return only totals, never individual log messages. The source choices are `app`, `azure`, `gcp`, `vercel`, `logs`, `report` and `endpoint`.

Match the file to the complete list of approved or kept measures, including hidden ones. Use 1 current version per ID. Resolve [new proposals and omissions](phase-6.md#build-the-sample) with the owner first. Each source must have a permitted binding for the exact measure ID and version.

The renderer applies page names, order, labels, widths, layout and visibility. **Hidden values remain in the page.** Exclude restricted measures from the server plan and the matching setup file for that audience.

By default this reader supplies current totals. For approved history, pass a server-controlled set of permitted rule pairs to `render_setup` in `history_for`. For example, use `history_for={("W2", "1")}` only after verifying the viewer may see the history for W2. Check the account, unit, dates and scope of every point in the server reader.

An authorized reader can return `series` with 2 to 12 objects containing only `period` and `value`. Use the same unit for all periods. The final point must match the current period and value. The setup file can select bars, a line or no chart. Missing, invalid or unauthorized history leaves the current number visible. Never use sample history or typed values to fill a gap.

## Use an existing HTTPS report

Use `https_reader` when an approved reporting route returns the JSON format below. For a different response format, use the host application's server reader. The example uses a reserved test address.

```python
from connection_setup import https_reader

read_jobs = https_reader("https://reports.example.invalid/jobs", token_for)
```

Configure one fixed address per permitted report on the server. Limit outbound connections to approved reporting hosts. Keep the address and credentials out of the setup file.

`token_for(viewer, account)` must recheck access and return a short-lived, read-only bearer token from the server. Bind it to the correct account and permitted report. The service must enforce that scope on each request.

The adapter sends a GET request to the fixed route. It sends no account identifier or rule names in the address. It uses a 5-second socket timeout and follows no redirects.

Return status 200 and content type `application/json`. Keep the response within 256 KiB.

```json
{
  "items": [
    {
      "id": "W2", "version": "1", "account": "fictional-test-account",
      "period": "Monday", "unit": "jobs", "asOf": "Tuesday",
      "updated": "2026-05-05T00:04:00Z", "value": "2", "comparison": "2"
    }
  ]
}
```

Return only the requested measures. Omit a missing reading. Omit `comparison` when no separate check exists.

The adapter drops unrelated fields. A failed report leaves other permitted reports visible. A denied read, a different account or an unexpected measure blocks the page.

## When a source fails

Keep the explanation factual. The card gives the next action separately. For **Unknown** or **Late data**, it tells the owner how to check for updates. The usual action stays in **Details** until a result is available.

Return separate results for independent sources. Omit a missing result instead of inventing a zero. Recheck the affected connection after a refresh.

| Event | Result |
| --- | --- |
| A permitted reading is missing or invalid | Show **Unknown** for that number. Keep other usable totals visible. |
| One reader times out | Its whole group remains **Unknown**. Other independent readers can still supply results. |
| Permission fails, the account differs or a rule is unexpected | Block the entire response. Never fall back to another account or the last page. |
