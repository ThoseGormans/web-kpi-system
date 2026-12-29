# Select useful app measures

## Choose the first recommendation

Start with the decision the owner wants to make. If they need to plan tomorrow's staffing, begin with confirmed bookings still due tomorrow. Website views alone cannot answer that question.

Prefer a completed outcome to a click. If two suggestions support the same decision, start with the one the records can prove. Keep a more important missing result visible with its smallest next check. Do not bury the owner's goal under easier counts. Combine repeated suggestions only when they count the same thing for the same people and dates.

When suggesting a change, explain how it would affect the decision. A fictional shop illustrates why the owner may need 2 related numbers.

| Month | Checkouts started | Paid orders | Share paid |
| --- | ---: | ---: | ---: |
| May | 100 | 70 | 70% |
| June | 150 | 90 | 60% |

Paid orders rose by 20. The share paid fell by 10 percentage points because starts grew faster than orders. Check where buyers stopped before suggesting a fix. The figures alone cannot tell you why they stopped.

Use the [Phase 1 app and code review](investigation.md#establish-the-scope) to identify features people can use. Then propose the basic measures that fit the owner's decisions. The baseline records each proposed rule and what the current evidence supports. Include a value only when the source proves it for the stated period or cutoff. The owner reviews these proposals in [Phase 2](review.md).

Check customer accounts, interactive sign-in, payments and shopping carts independently. A paid subscription can have no cart. A guest checkout can accept payments without a customer account. Exclude a feature that falls outside the app's scope. If its presence is unclear, record the open fact. Keep an applicable recommendation when its source is missing and explain the gap.

For a new guided review, organize the proposals into [starter sets](starter.md). Use individual cards when requested or already in progress. Keep a narrower question focused on the decision the owner raised.

## General website and app health

For HTTP apps in a full review, include **5xx server errors** and **403 access denials** as distinct optional measures in Recommended. In individual review, offer each on its own card. Keep gaps visible when evidence is missing. Allow either measure to be removed.

For an app with customer accounts, consider the account measures below. Consider sign-in counts when users sign in. A staff login alone does not establish that customers have accounts. An anonymous app can have visitors or sessions if those measures serve the owner and the permitted records support them. Name the unit. Accounts, people, households, devices, sessions and events can give different counts.

| Candidate | What can establish the count? | Example owner decision |
| --- | --- | --- |
| Total users | Count distinct eligible accounts at a stated cutoff when accounts are the unit. Use the account source. | Check how many accounts need support today. |
| New users | Count distinct accounts created during the period when registration is the chosen milestone. Check creation and deletion history. | Check whether registration volume changed this month. |
| Active users | Count each eligible account once if it performed a defined, meaningful action during the period. | Decide whether to improve the main task for returning users. |
| Successful and failed logins | Count confirmed interactive sign-ins and failed customer sign-in attempts separately. Exclude automatic refreshes and duplicate log records. | Decide whether sign-in failures need investigation. |
| Service errors | Count eligible requests with a final server error, once per request at the chosen observation point. HTTP 503 is part of 5xx. | Find which operation lost service during the period. |
| Completed core actions | Count distinct saved outcomes using the record that confirms completion. Name the action in the KPI. | Decide where users need help completing their work. |

For active users, specify the eligible population, action, period and time zone. For example, “distinct accounts that saved a booking this week.” Inactivity needs a complete eligible account list and complete activity coverage. Missing events alone cannot establish inactivity.

Count unique accounts signing in separately from total login events. Use a verified authentication event or outcome that distinguishes customer sign-in from silent renewal. Call first visits “first visits” when the source cannot prove registration. Separate deletion requests from completed deletions. A current account list cannot reconstruct deleted accounts or historical totals.

## Identify the task type

Use the features found in the app review. Name the owner decision and the record that proves success. These are examples to adapt.

| If the app supports this work | Possible count | Evidence needed |
| --- | --- | --- |
| Sell products | Orders created today | Distinct stored orders with a creation time. A checkout click proves only an attempt. |
| Accept payments | Successful payments this week | Distinct payment IDs with a confirmed capture or settlement time, using the stage the proposed rule names. A checkout redirect, authorization hold or repeated notification cannot prove another payment. |
| Maintain shopping carts | Open carts now, or carts idle at the cutoff | A current cart record and state. To measure idle time, use the last shopper change and a stated interval. Exclude completed carts. |
| Book an appointment | Bookings confirmed this week | A first confirmation record for each eligible booking. A booked visit can still be cancelled. |
| Manage belongings | Current properties or locations, or new items saved this month | A complete current list for totals, or complete creation records for additions. |
| Keep documents or tasks | Documents saved or tasks completed during the period | A successful save or completion record and its time. |
| Create backups | Backups created during the period | A confirmed creation record and completion time. Starting a job cannot prove it created a backup. |

For another app, use its own feature and outcome. Count a backup's creation independently of restore success. Report a feature defect separately if the evidence reveals one. A collection recommendation does not authorize a feature repair.

Prefer counts and simple success or failure measures. Use a rate, duration, funnel, score or breakdown only when it changes a decision. For example, 4 failed bookings means something different among 10 attempts than among 1,000. For a rate, show both counts and check the full eligible population. If user-perceived speed matters, use the [performance guidance](performance.md).

## Compare expected measures with current KPIs

Start with permitted application records, logs, and existing reports. Identify the authoritative record, key, timestamp, scope, and collection coverage for the proposed period. Compare the current calculation with the proposed rule. For searches with limited coverage, say “not found in the sources checked.”

Classify the recommendation before offering it. The label concerns the proposed rule, source access and period. A verified value requires a separate check.

| Feasibility | When to use it |
| --- | --- |
| Measurable now | The permitted source has the required outcome records, keys and coverage. Describe the existing calculation or smallest read needed. |
| Needs a small collection change | A defined, local addition at an existing collection point can supply the missing outcome or field. State when future coverage can start. |
| Needs substantial work or unavailable access | Source access is missing, coverage cannot be established, or the change needs significant new work. Explain why. Keep this as a separate scope decision. |

Count **0** only when complete, permitted records for the defined scope and period establish zero. Use **Unknown** for unsupported counts or history. A source can support this week's count while leaving last year's count Unknown. Show known periods separately. Continue with independent measures.

When resuming, preserve historical audit labels such as **Existing** or **Different rule**, IDs, versions and decisions. The feasibility label answers a separate question. A displayed KPI can still depend on incomplete records.

## Application health dashboard

An existing app dashboard or alert can help locate a current rule or source. Check it when relevant and permitted. A configured alert establishes its configuration. Confirm occurrences from independent records. Dashboard design requires its own request.

### Application errors

For an HTTP service, investigate final 5xx responses when useful. Count 503 separately if service availability needs a closer look. Count each request once at a consistent source. A missing log stream cannot prove a day without errors. A 403 can be an intended denial. Distinguish confirmed task failure from a logged error or a high severity label. Keep exception text, private identifiers and request contents out of the register.

## Paid subscriptions and advertising

For a subscription app, the owner may need paying subscriptions or fees collected. Use confirmed payment records. Identify the treatment of reversals, taxes and currency. For an ad-supported service, use settled advertiser payments if the question concerns cash received. A count of ad views answers a different question.

## Expand one page on request

During [maintenance](phase-7.md), compare the new outcome with saved rules before adding a proposal. A second route to the same paid order reuses its existing KPI. A return awaiting a refund answers a different question. Skip a static page with no decision to support.

When the owner needs more detail, link the new rule or breakdown to the parent KPI ID and version. Check the denominator, source coverage and reader's access. Use Unknown for an unavailable group. In Phase 1, record the proposed detail in the baseline. In Phase 2, review it with the affected KPI. Reopen only definitions whose rules change.

<a id="other-tasks-and-research"></a>

## Research suitable measures

When a definition or industry convention needs research, use an authoritative public source in the permitted scope. Save the link, date checked and why it fits. Use generic search terms. Keep project names, customer details, identifiers and private queries out of public searches.

External definitions and thresholds are proposals. Establish what the app records with project evidence. A limited or offline review can proceed with that evidence. State which assumptions remain. For starting points, see [GOV.UK service measures](https://www.gov.uk/service-manual/measuring-success/how-to-set-performance-metrics-for-your-service) and [Google's HEART research](https://research.google/pubs/measuring-the-user-experience-on-a-large-scale-user-centered-metrics-for-web-applications/).
