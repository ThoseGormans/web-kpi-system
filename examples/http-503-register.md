# Birch Library · Suggested numbers to track

Private · Report version 2 · Owner approval pending

This example uses fictional records.

Start with **What we found**. Read the **Decision cards** to compare your choices. Use **Selected definitions** to check how each number is counted.

- **Application type** · Library catalog
- **What we found** · Two of four catalog replies returned HTTP 503 in the checked minute. The full day's rate is unknown.
- **Who and when** · Public catalog · August 4, 2026 · Coordinated Universal Time (UTC)
- **What we examined** · Fictional evidence covers one minute of edge replies (E1), a controlled trace (E2), and the operator's settings (E3).

**Continual KPI monitoring** · Ask your assistant to check for useful numbers each time you work together on a page. You can also say **Update my dashboard**. Open the dashboard page you want. Under **Add KPI → New suggestions**, select **Add** to place a widget. Your other widgets stay in place.

**Optional live dashboard** · Ask “Help me build a live dashboard using my current setup.” The AI assistant reviews the setup you allow it to see and suggests a private plan. You choose what to connect. Ask **Check my dashboard** to compare the refreshed numbers with your records.

## Task checks (1)

### T1 · Open the public catalog

- **User action** · A reader opens the catalog. The edge is the gateway that sends the final reply.
- **Saved record** · E1 lists four final edge statuses in order. They were 200, 503, 503, and 200.
- **Report result** · The operator has no dashboard for final catalog replies.
- **Current rule** · The operator reviews application exceptions when someone reports an outage.
- **Our check** · ` The independent edge counter in E3 also shows four eligible replies from 10:00 to 10:01 UTC. `
- **Still unknown** · The remaining minutes and the number of readers affected are unknown.
- **Next step** · Check whether each complete day's replies can reach a private report before the logs expire.

## User journey (1)

### Look up a book

- **People and records** · A reader opens the public catalog through its gateway.
- **User goal** · Receive a usable catalog page.
- **Start** · The gateway receives a catalog request.
- **Usable outcome** · The reader can see and use the catalog.
- **Project evidence** · E1 covers final gateway replies. The reader's screen was unavailable.

## Research source (1)

### RFC 9110 · HTTP 503 Service Unavailable

- **Public source** · <https://www.rfc-editor.org/rfc/rfc9110.html#section-15.6.4>
- **Date checked** · 2026-12-07
- **Why it fits** · Count the status on final replies. Failures before a reply need separate evidence.
- **Source definition** · HTTP 503 reports temporary inability to handle a request. An overloaded server can also refuse a connection.
- **Related KPI IDs** · R1

## Coverage audit (1)

### Share of catalog replies returning HTTP 503

- **KPI ID** · R1
- **Coverage status** · Data missing
- **Priority** · Core
- **Current rule** · The operator currently reviews app exceptions.
- **Fields and access** · E1 contains gateway replies. E2 traces controlled requests between gateway and application using a shared test key.
- **Coverage and checks** · E3 confirms the eligible total for one minute and seven-day raw retention. Daily coverage remains unverified.
- **Measurement gaps** · Verify daily completeness against the gateway's independent count and locate any older archives.
- **Reason for choice** · Define the rate to help catalog operators investigate unavailable replies.
- **Business question** · How often does a public catalog request receive a temporary unavailability reply?
- **Qualifying outcome** · The gateway sends a final catalog reply with status 503.
- **What could mislead** · An exception can end in a successful reply. Adding gateway and app records can count one reply twice.
- **Review status** · Selected
- **Decision ID** · dc01
- **Rule version** · 1

## What the evidence shows (1)

### Two unavailable replies in the checked minute

- **Counts and periods** · ` Two of four final replies were 503 from 10:00 to 10:01 UTC. No other minute was checked. `
- **Observation** · The independent gateway counter agrees with the four replies in E1.
- **Interpretation** · The 50% share describes this minute. The sample cannot establish a daily rate or an outage cause.
- **Breakdown** · The records identify the public catalog. They provide no reader geography.
- **Decision** · Find complete daily records before comparing days or changing service capacity.
- **Limits** · A gateway reply cannot establish whether the reader saw a usable page.

## Page map (1)

### Catalog operations

- **Where it starts** · The public catalog gateway sends each final response.
- **Where results appear** · Proposed private reliability chart with both counts, coverage, and update time.
- **Who can see it** · Authorized catalog operators.
- **KPI IDs** · R1 (rule 1)
- **Draft change** · Draft only. After approval, chart complete daily counts and distinguish missing or stale dates.

## Journey measurement (0)

## Decision cards (1)

### dc01 · Share of catalog replies returning HTTP 503

- **KPI ID** · R1
- **Rule version** · 1
- **Existing coverage** · Data missing
- **Why it matters** · I recommend this first because the replies readers receive can help the operator decide where to investigate an outage.
- **What to track** · Count final unavailable replies and all final replies from the same gateway and catalog.
- **Fictional example** · If four catalog requests finish and two receive HTTP 503, the share is 50%.
- **Possible filters** · Choose a UTC day or a range of days.
- **Optional detail** · Add route detail only if operators need it and can verify coverage for each route.
- **Proposed readers** · The catalog's operators.
- **Possible source** · The gateway records the reply sent for each catalog request.
- **Known gaps** · Only one minute was checked. No daily report currently exists.
- **Owner choice** · Yes

## Selected definitions (1)

### Service reliability

#### dc01 · R1 · Share of catalog replies returning HTTP 503

- **Rule version** · 1
- **Counting rule** · Count final catalog replies with status 503. Divide by all eligible final catalog replies. Multiply by 100.
- **Purpose** · See how often readers receive a service unavailable reply. Use both counts to decide when to investigate.
- **Category** · Service reliability
- **Eligible population** · All final edge replies to public catalog requests from readers.
- **Period** · One UTC day. For a date range, sum both counts only when every requested day is complete. Otherwise show Unknown for the range and identify the missing dates.
- **What to exclude** · Exclude probes, other sites, other routes, and requests without a final reply. Each new reader retry is a separate request.
- **Time zone** · UTC, the clock used by the gateway.
- **Selected filters** · Choose the day or date range for the public catalog.
- **Who can see it** · Authorized catalog operators.
- **Display page** · Proposed reliability view for the catalog operator.
- **Source** · The edge log records the final status sent for each request. A separate gateway counter checks coverage.
- **Fictional example** · Two final 503 replies among four eligible replies give 50% for the minute.
- **Measurement gaps** · Only one minute was reconciled. Daily completeness, historic coverage, and a durable feed still need verification.
- **Detailed calculation** · Filter to public reader traffic for this catalog. Deduplicate final replies by requestKey. Group by UTC completion day. Divide final 503 replies by all final replies in that group.
- **Source fields and access** · E1 contains requestKey, finishedAt, site, routeGroup, trafficClass, and finalStatus. E3 counts all eligible final replies independently at the same edge.
- **Current tracking** · Final replies are recorded at the edge. Recording every outgoing status at the application remains unverified.
- **Acceptance test** · E1 gives 2 of 4 or 50%. Replay one duplicate and expect the same counts. A missing day makes the requested range unknown. A complete period with no eligible replies has no rate.

##### Dashboard feed

**Where the number comes from**

- **Current setup** · The gateway log records the final status (E1). It recorded a 503 before the app ran (E2). The operator found no dashboard feed (E3). App logging still needs a check.
- **Source and fields** · Read the restricted gateway log. Use the request key, finish time, site, route, traffic type, and final status. Check the same traffic in the gateway counter (E3).
- **Proposed changes** · After approval, read unsampled edge replies and deduplicate by request. Replace each day's counts and coverage together. Serve only aggregates to authorized operators.

**How far back you can look**

- **Refresh schedule** · Propose updates every 15 minutes. Show the last complete time. Mark an open day provisional. Flag data as stale after 30 minutes without an update.
- **History to keep** · The gateway is set to keep raw logs for 7 days (E3). Only one minute has verified coverage. The operator wants 365 days of daily counts.
- **Past coverage** · Check each available day against the gateway counter before importing it. Older days need a verified archive. Otherwise start with the first full UTC day of checked collection. Show earlier unsupported dates as unknown.

**Keeping the feed running**

- **Systems needed** · Propose a scheduled reader and a daily table in the existing database. Check capacity, price reads and storage, and estimate the access needed. Ask for approval before changing access.
- **Who maintains it** · The catalog operator would monitor delays, dropped rows, and sampling. Mark incomplete dates unknown. Retry missing windows before raw logs expire.
- **How to check it** · In E2, one controlled request had a handled exception and ended in 200. Another had 503 at both layers. Count that reply once. Reconcile eligible totals to the edge counter.

**Draft implementation prompt**

> Attach http-503-register.md for Birch Library, report version 2. Use dc01 · R1 · Share of catalog replies returning HTTP 503 · Rule version 1. Attach the Phase 1 approval recorded in STATUS.md or its project equivalent. Attach the Phase 2 decision that permits this local change for this rule and scope. If an attachment or permission is missing, ask for it before editing.
>
> Use the selected calculation, source, time zone, and exclusions in that entry. Population: All final edge replies to public catalog requests from readers. Audience: Authorized catalog operators. Display: Proposed reliability view for the catalog operator.
>
> Change: After approval, read the gateway log every 15 minutes. Count each request once. Save both daily counts in the existing database. Show the percentage to catalog operators. Test: E1 gives 2 of 4 or 50%. Replay one duplicate and expect the same counts. A missing day makes the requested range unknown. A complete period with no eligible replies has no rate. Use the Dashboard feed section of this entry for the source, refresh schedule, history, and checks. Confirm coverage before reporting values for earlier dates.

## Excluded recommendations (0)

Phase 1 stays open. Ask the owner to approve the PDF and register for report version 2. Get separate permission for app changes, commits, pushes, or deployment.
