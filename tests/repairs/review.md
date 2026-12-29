# Alder Repairs

[Event records](events.csv) · [Saved requests](requests.csv)

Use these notes with the 2 data files to review how build 18 handles repair requests. Keep build 18 as the starting point for comparisons with a later form or report.

All records are fictional. All times use Coordinated Universal Time (UTC).

## Owner note

Residents send repair requests on the website or in the mobile app. I use the daily report to decide when to assign more staff to new requests. Support staff also want to know where residents need help.

This is a repair service. Our priority is daily staffing on the manager’s report page. We have no approved targets, page changes, or releases.

## Local walkthrough notes from build 18

| Role | Location | Observed text or action |
| --- | --- | --- |
| Resident | Website, /repairs/new | The form shows Save draft and Send request. |
| Resident | Website, /repairs/drafts | The resident can open or discard a draft. |
| Resident | App, My repairs | The resident can open a draft from the website. |
| Resident | App, Send request | The app shows Waiting for connection when it cannot contact the service. |
| Manager | Website, /reports/requests | For May 4, New requests shows 6. |
| Manager | App, Daily report | For May 4, New requests shows 2. |
| Supervisor | Website, /reports/resolution | The menu shows Time to resolve. The reviewer could not open the report. |

## Developer note

The service assigns a task identifier (ID) when a resident starts a draft. The same ID applies on both clients. A new draft gets a new ID.

The database permits 1 request per task ID. Each client assigns a new event ID to each button press. If the event queue sends an event again, it uses the original event ID.

The files contain all stored event rows and request rows for the test workspace. The records cover May 4, 2026 at 00:00 through May 5 at 00:10.

Both reports use the same workspace. There is no other report filter.

The packet contains no client delivery logs, service error logs, or resolution records. No running site is available.

## Source excerpts

```js
// web/repair.js
async function send(task) {
  track("send_pressed", task.id)
  const result = await api.submit(task.id)
  if (result.ok) showReceipt(result.requestId)
  else showRetry()
}

// app/repair.js
function send(task) {
  track("send_pressed", task.id)
  outbox.enqueue(task.id)
}

// service/submit.js
async function submit(taskId) {
  await validateDraft(taskId)
  return requests.insertOrReturnExisting(taskId)
}
```

## Daily report queries

The report sets `:start` to midnight on the selected day. It sets `:end` to midnight on the next day. The selected day in both reports is May 4.

```sql
-- web/reports/new-requests.sql
SELECT COUNT(*) AS new_requests
FROM events
WHERE name = 'send_pressed'
  AND occurred_at >= :start AND occurred_at < :end;

-- app/reports/new-requests.sql
SELECT COUNT(*) AS new_requests
FROM requests
WHERE created_at >= :start AND created_at < :end;
```
