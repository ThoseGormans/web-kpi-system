# Find performance and reliability KPIs

Choose a task the user needs to finish. Find the first moment they can take the next action. Check whether the app records that moment using evidence you may read.

## Map the journey

For each important journey, name the user, goal, start action, and visible or saved outcome. Record what a slow or failed attempt would prevent. These examples are proposals for an inventory app.

| Journey and goal | Possible start | Evidence of readiness or completion |
| --- | --- | --- |
| Open the app to start work | User launches the app or opens its address | The intended signed-in or public view accepts the next action. |
| Load properties to select one | User requests the property list | The correct authorized list, or a confirmed empty list, is visible and usable. |
| Switch properties to work in another one | User selects a property | The selected property and its permitted contents are usable. Results from the previous property cannot complete this attempt. |
| Load inventory or documents to inspect records | User requests the view | Record first usable results separately from completion of the requested page or result set. Define which scope each timing covers. |
| Search for an item | User submits a search or changes the search input | Results for the current request, or a confirmed empty result, become visible. |
| Open a result to inspect the item | User selects a result | The authorized detail view for that item becomes usable. |
| Save an item to keep a record | User submits a valid item | A durable save is confirmed. Record local acceptance and visible confirmation separately if both matter. |
| Check for recalls | User requests a check | The check finishes for the intended scope. Opening the recall page alone gives no evidence of completion. |
| Generate a report to use or share | User requests the report | The permitted user can open the completed report. A queued job alone gives no evidence of usability. |

## Choose the measures

Recommend a small set that supports an owner decision. **Properties ready time** can show whether to investigate the initial wait for the property list. Measure switching separately if that journey matters. Compare first usable inventory with completion of the requested inventory view to locate a long wait.

For **Search results ready time**, choose the start that matches the question. From the first relevant keystroke, the measure includes typing and the wait before the app sends the search (debounce). From submission or dispatch, it covers only the time after that point.

Label the chosen start. Match the finish to the current request. A stale response, a loading placeholder, or a successful HTTP response alone cannot establish readiness.

For **Search completion rate**, group eligible attempts by start time. Follow those same attempts to the agreed cutoff, including starts near the end of the period. Count a current visible answer, including a confirmed empty result, as a technical success. Divide successful attempts by all eligible attempts in that group. Finding the desired item needs separate evidence.

For **Interaction responsiveness**, measure the delay from input to visible feedback. Check typing, opening filters, changing properties, and selecting results. A filter can respond immediately while the user still waits for the requested records.

For **Task reliability**, count eligible attempts by outcome for each important journey. Keep network, server, and rendering times as diagnostics unless a separate decision needs one of them.

## Check the iOS app

When the app has an iOS client, review its existing application reports. Check permitted App Store Connect, Xcode Organizer, or app records. Record the app version, iOS version, reporting period, source, and population covered.

- For acquisition, compare first-time downloads with recorded first opens when both sources permit it. Identify what each source counts.
- Use sessions and active devices to check use. For retention, name the starting group and the return period. For release adoption, define what counts as using the release and which devices qualify.
- Check crashes and hangs separately. Record each source's unit. A crash-free session rate needs eligible sessions and evidence identifying sessions with a crash.
- Check launch time and time until the first important screen is usable. Apple's launch measurement ends at the first frame. An app that resumes may already have a running process.
- Check whether a task succeeded after offline use or a retry. A request can fail before any HTTP response arrives.

App Store downloads, devices, sessions, and customer accounts count different things. Identify opt-in limits, reporting delays, and missing releases. Mark unavailable values **Unknown**. Compare versions only when their populations and measurement rules are comparable.

Apple describes the available usage measures and their coverage. Recheck the applicable definitions for the review. Sources checked on December 7, 2026. [App usage](https://developer.apple.com/help/app-store-connect-analytics/engagement/app-usage/) · [Launch time](https://developer.apple.com/documentation/xcode/reducing-your-app-s-launch-time) · [Xcode Organizer performance reports](https://developer.apple.com/documentation/Xcode/analyzing-the-performance-of-your-shipping-app)

## Define and audit each candidate

Record the decision, reader, display location, and action a poor result would trigger. Specify the unit, eligible attempts, start, finish, clock, reporting period, and exclusions. Propose these settings during discovery. Use the [Phase 1 interview](phase-1.md#present-one-recommendation) to settle them one at a time after **Yes**.

1. Trace the start and finish through permitted client and service evidence. Record the source, fields, versions, collection limits, sampling, and missing events. Check which clients and periods have durable records.
2. Match both ends to the same attempt. Use elapsed time from one monotonic clock with the same time origin. Do not subtract browser and server timestamps from each other.
3. Specify how a retry or a new user action affects the attempt count. Count duplicate events for one attempt once. Record a superseded search separately so its reply cannot complete a newer attempt.
4. Set the observation cutoff. Distinguish success, error, timeout, cancellation, and unfinished work still observed at cutoff. Use the app's documented timeout when available. A missing finish alone cannot prove a timeout or cancellation.
5. Show missing outcomes and missing timing pairs separately. Include independently confirmed successes in completion totals even if a timing pair is missing. Use only valid pairs for duration statistics.
6. If missing outcomes could change the rate, show **Unknown**. If both bounds are known, also show the possible range. An empty eligible population has no rate.

Give each eligible attempt one outcome at the cutoff. Define how a replacement search affects eligibility. If you exclude replacements, show their count beside the rate.

A late success can show recovery after a timeout. Keep the outcome recorded at the agreed deadline.

Mark groups as provisional until their observation window ends. If you cannot verify coverage of search starts, the denominator and the overall rate are unknown.

**Fictional example.** Of 10 eligible searches, 6 displayed matching results and 2 displayed a confirmed empty result. One timed out and 1 failed.

Technical completion was 8 of 10 (80%). If only 7 successes have paired times, the duration sample has 7 attempts.

## Compare periods and set targets

Show the median, a suitable slow-end percentile, and the number of valid timings. For example, the 95th percentile helps examine the slowest portion when enough observations exist. Record the percentile method. Beside the timings, show eligible attempts, failures by type, unfinished attempts, and missing observations.

Compare like conditions. Consider first and repeat visits, cached and newly fetched data, initial and in-app navigation, and result set size. Check device group, connection, offline use, property switches, and pagination where they affect the decision. Use only necessary, permitted groups.

Check whether collection changed or a condition became more common between periods. A few slow attempts can change the reported percentile in a small sample. Give the sample counts and explain their limits.

Use **Unknown** when the evidence cannot support the comparison.

Measure a baseline before proposing a target. Explain the effect of a delay on the user's task and why the proposed target fits. If baseline data is missing, record the gap and the next permitted check. A published threshold applies to its defined measure and population.

## Protect the data

Restrict operational results to authorized readers. Use permitted aggregates and minimal attempt identifiers. Exclude passwords, tokens, raw search terms, private record contents, and identifying URLs from collection. Do not add instrumentation, install tools, or run hosted tests without authorization.

## Research sources

These official references were checked on December 6, 2026. Check current guidance for the platforms in scope. Record the source, date, and its relevance for each proposed measure. Keep project details out of public searches.

- W3C explains how app-defined marks can measure intervals between specific events. Use this to investigate what the app can observe. [User Timing, March 11, 2026 draft](https://www.w3.org/TR/user-timing/)
- W3C describes monotonic clocks and time origins. Use this to check that timing pairs are comparable. [High Resolution Time, November 6, 2026 draft](https://www.w3.org/TR/hr-time-3/)
- W3C describes time from a supported interaction to the next paint. Check support and coverage before using it for responsiveness. [Event Timing API, November 13, 2026 draft](https://www.w3.org/TR/event-timing/)
- Android distinguishes the first frame from a fully usable app. Check which state the startup signal measures. [Android Developers, App startup time, updated November 16, 2026](https://developer.android.com/topic/performance/issues/launch-time)
- Google's reliability guidance explains how successful outcomes and eligible attempts form a rate. Use it to select a denominator and examine collection gaps. [The Site Reliability Workbook, Implementing SLOs](https://sre.google/workbook/implementing-slos/)
- Google explains percentile and threshold choices for Core Web Vitals. Use its reasoning to examine whether a percentile fits the local journey. [How the Core Web Vitals metrics thresholds were defined, updated May 7, 2025](https://web.dev/articles/defining-core-web-vitals-thresholds)
