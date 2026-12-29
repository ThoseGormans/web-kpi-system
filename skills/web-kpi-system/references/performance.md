# Find performance and reliability KPIs

Start with a count of successful or failed core actions. Use this reference when a question about reliability or waiting time affects an owner's decision. For example, a service owner may need to know whether a customer can use the booking results after searching.

## Map the journey

Choose the task in scope. Define the starting action and the visible or saved outcome. For a search, an empty result can be a valid answer. Match it to the current request. A loading message, stale response, or successful server response alone cannot establish that the results became usable.

## Choose the measures

On a [new or changed page](phase-7.md), reuse the existing end-to-end measure if the outcome is the same. Check for new failure paths. Do not count a retried request as another customer action.

| Owner question | Candidate | Evidence needed |
| --- | --- | --- |
| How often did a task fail? | Count of confirmed failures during the period | A final failed outcome and a key to distinguish a retry from another task. |
| What share of searches finished? | Completed searches divided by eligible attempts | Evidence of starts and visible results, including confirmed empty results, for the same attempts. |
| How long did the customer wait? | Elapsed time until the screen became usable | A defined start and matching visible finish from the same clock. |

Use a count when it answers the question. Add a rate only when the records support the denominator. Use timing only when it informs an action. Keep network and server timings as diagnostic details unless the owner needs them separately.

## Define and audit each candidate

In Phase 1, check the existing fields and coverage. Use the [source guide](sources.md) to identify the smallest collection change. Leave unsupported history **Unknown**. In Phase 2, reuse approved choices about scope and period. Ask one question only when the answer changes the measurement or plan.

For duration, match both timestamps to the same attempt and clock. State whether search time includes typing or the wait before submission. Never subtract a browser timestamp from a server timestamp.

For success or failure, define the eligible starts, observation cutoff, and treatment of retries and cancellations. A missing finish cannot prove failure or a timeout. Keep incomplete attempts visible. A confirmed success without both timestamps can count as a success, but it has no measured duration.

**Fictional check.** An app starts 3 searches. One shows matching results, one shows a confirmed empty result, and one records a timeout. The completion count is 2. With full coverage, the completion rate is 2 of 3.

On the [sample dashboard](dashboard.md#choose-the-starting-page-and-suggestions), label this number **Searches that finished**. Show both counts in **Details**. If the logs record only starts, the number of completed searches remains **Unknown**.

## Compare periods and set targets

When reviewing duration, show the median, a suitable slow-end percentile when the sample permits, and the count of valid observations. Show failures and missing observations alongside successful timings. Compare similar conditions, such as initial loads or cached results. Use a measured baseline before proposing a target. Report **Unknown** when the records cannot support the comparison.

## Check the iOS app

Use this section only for a relevant iOS question. Read permitted existing reports. Check the app release, reporting period, coverage, and unit. Downloads, active devices, sessions, and customer accounts measure different things. A crash-free rate needs both qualifying sessions and recorded crashes linked to them. A first frame alone does not establish that a screen accepts input. [Apple app usage](https://developer.apple.com/help/app-store-connect-analytics/engagement/app-usage/) · [Launch time](https://developer.apple.com/documentation/xcode/reducing-your-app-s-launch-time)

## Protect the data

Use the minimum permitted fields. Keep raw search terms, private record contents, tokens, and identifying URLs out of artifacts. Any new collection, tool installation, or hosted test needs the applicable authorization.

## Research sources

If a technical definition is unclear, consult the guidance for that platform. Record its relevance and date when used. Public guidance cannot establish the app's actual result. [W3C User Timing](https://www.w3.org/TR/user-timing/) · [W3C High Resolution Time](https://www.w3.org/TR/hr-time-3/) · [Android startup time](https://developer.android.com/topic/performance/issues/launch-time)
