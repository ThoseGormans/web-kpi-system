# Cedar Classes · Suggested numbers to track

Private · Report version 4 · Owner approval pending

This example uses fictional records.

Start with **What we found**. Read the **Decision cards** to compare your choices. Use **Selected definitions** to check how each number is counted.

- **Application type** · Class booking service
- **What we found** · The site saved 3 confirmed bookings. The records cannot show how often people finish a booking.
- **Who and when** · Owner · Class bookings · June 1 to 7, 2026 · Coordinated Universal Time (UTC)
- **What we examined** · We read the owner's notes (E1) and booking list (E2). We had no access to screens, code, or live bookings.

**Continual KPI monitoring** · Ask your assistant to check for useful numbers each time you work together on a page. You can also say **Update my dashboard**. Open the dashboard page you want. Under **Add KPI → New suggestions**, select **Add** to place a widget. Your other widgets stay in place.

**Optional live dashboard** · Ask “Help me build a live dashboard using my current setup.” The AI assistant reviews the setup you allow it to see and suggests a private plan. You choose what to connect. Ask **Check my dashboard** to compare the refreshed numbers with your records.

## Task checks (1)

### T1 · Book a class

- **User action** · A visitor selects a class and submits the booking form. The owner describes this step in E1.
- **Saved record** · Link unverified. The list (E2) gives each booking's identifier and confirmation time. We cannot trace it to the original form entry.
- **Report result** · The owner reports no dashboard or booking totals (E1).
- **Current rule** · The owner has no rule for counting bookings.
- **Our check** · E2 shows 1 confirmation on June 2 and 2 on June 5. That gives 3 confirmed bookings.
- **Still unknown** · The number of attempts is unknown. A booking completion rate needs all attempts and their outcomes.
- **Next step** · Look for a record of each booking attempt. See if each confirmation points to the attempt.

## User journey (1)

### Book a place in a class

- **People and records** · A visitor selects a class. The owner reviews bookings.
- **User goal** · Reserve a place and see that the booking succeeded.
- **Start** · The visitor starts filling in the booking form.
- **Usable outcome** · The service saves the booking and the visitor receives a usable confirmation.
- **Project evidence** · E1 describes form submission. E2 lists saved confirmations. The visitor's screen was unavailable.

## Research source (3)

### Square · Booking status

- **Public source** · <https://developer.squareup.com/reference/square/enums/BookingStatus>
- **Date checked** · 2026-12-06
- **Why it fits** · Use confirmation as the outcome for this class service. E1 and E2 supply the local evidence.
- **Source definition** · Square distinguishes a booking awaiting acceptance from one the seller has accepted.
- **Related KPI IDs** · B1

### Google Analytics · Traffic acquisition report

- **Public source** · <https://support.google.com/analytics/answer/12923437>
- **Date checked** · 2026-12-06
- **Why it fits** · Use the idea of a defined starting group. A booking attempt is the relevant unit for this owner's question.
- **Source definition** · Its session key event rate measures the share of sessions that included a chosen event.
- **Related KPI IDs** · B2

### Google Analytics · Pages and screens report

- **Public source** · <https://support.google.com/analytics/answer/12926732>
- **Date checked** · 2026-12-06
- **Why it fits** · This rule explains why form views can exceed the number of people trying to book.
- **Source definition** · Page views count repeat openings of a page.
- **Related KPI IDs** · B3

## Coverage audit (4)

### Weekly confirmed bookings

- **KPI ID** · B1
- **Coverage status** · Can calculate
- **Priority** · Core
- **Current rule** · The owner reports no booking count in E1.
- **Fields and access** · E2 contains bookingKey and confirmedAt for one owner's classes.
- **Coverage and checks** · E1 identifies E2 as the week's complete first confirmations. E2 has three distinct booking keys.
- **Measurement gaps** · The live source was unavailable. Verify first-confirmation storage and the owner filter before implementation.
- **Reason for choice** · Select the count to help the owner decide whether session capacity needs review.
- **Business question** · How many bookings did this owner's classes receive?
- **Qualifying outcome** · The service confirms a booking for the first time.
- **What could mislead** · A repeated notice from an earlier booking could inflate the count.
- **Review status** · Selected
- **Decision ID** · dc01
- **Rule version** · 1

### Booking completion rate

- **KPI ID** · B2
- **Coverage status** · Data missing
- **Priority** · Core
- **Current rule** · E1 reports no completion rate.
- **Fields and access** · E2 provides confirmations but no attempt key or start timestamp.
- **Coverage and checks** · The owner supplied one week of confirmations and no list of starts.
- **Measurement gaps** · Check whether starts and linked confirmations exist before measuring a rate.
- **Reason for choice** · Select this rule because it can help the owner decide when to investigate the form.
- **Business question** · What share of booking starts reaches confirmation within a day?
- **Qualifying outcome** · A booking attempt reaches a linked confirmation within 24 hours of starting.
- **What could mislead** · Using only confirmations would hide people who left before finishing.
- **Review status** · Selected
- **Decision ID** · dc02
- **Rule version** · 1

### Visits to the booking form

- **KPI ID** · B3
- **Coverage status** · Unknown
- **Priority** · Supporting
- **Current rule** · A matching report was not found in the sources checked. Existing page tracking remains unverified.
- **Fields and access** · Neither E1 nor E2 establishes whether the site records page views.
- **Coverage and checks** · No view history or site configuration was available.
- **Measurement gaps** · Check whether page tracking exists and whether it covers the owner's form.
- **Reason for choice** · Offer this supporting measure to explain how often people open the form.
- **Business question** · How often did visitors open the form?
- **Qualifying outcome** · The booking form opens and a view is recorded.
- **What could mislead** · One visitor can open the form more than once.
- **Review status** · Owner declined
- **Decision ID** · dc03
- **Rule version** · 1

### Time to a usable confirmation

- **KPI ID** · B4
- **Coverage status** · Unknown
- **Priority** · Supporting
- **Current rule** · E1 describes the form but provides no timing rule.
- **Fields and access** · Only a confirmation timestamp is available in E2.
- **Coverage and checks** · The review could not observe a visitor's start or visible result.
- **Measurement gaps** · Verify both points on the same visitor attempt.
- **Reason for choice** · Defer this diagnostic until the owner sees a delay worth investigating.
- **Business question** · How long does someone wait to see a usable confirmation?
- **Qualifying outcome** · The visitor can see a usable confirmation for the submitted booking.
- **What could mislead** · A saved time alone cannot show when the visitor saw a usable result.
- **Review status** · Not offered

## What the evidence shows (1)

### What one week can tell the class owner

- **Counts and periods** · One booking was confirmed on June 2 and two on June 5. There were three that week.
- **Observation** · E2 records all three confirmations. No earlier week or attempt count was supplied.
- **Interpretation** · Friday had one more confirmation than Tuesday. One week cannot establish a change in demand.
- **Breakdown** · Venue country, state, and city are unavailable. All 3 bookings have Unknown venue geography.
- **Decision** · Review another complete week and class capacity before adding a session.
- **Limits** · A visitor's home address cannot establish the class venue. The reason for the daily difference is unknown.

## Page map (1)

### Weekly bookings for the owner

- **Where it starts** · Public booking form and the service that saves confirmations.
- **Where results appear** · Proposed private booking summary. The live page was unavailable.
- **Who can see it** · The signed-in class owner, for their own classes.
- **KPI IDs** · B1 (rule 1), B2 (rule 1)
- **Draft change** · Draft only. Use the selected rules on the private summary after the owner approves implementation.

## Journey measurement (0)

## Decision cards (3)

### dc01 · Weekly confirmed bookings

- **KPI ID** · B1
- **Rule version** · 1
- **Existing coverage** · Can calculate
- **Why it matters** · How many bookings did people finish this week? Compare demand before adding sessions.
- **What to track** · Count a booking once when the service first confirms it.
- **Fictional example** · Imagine three bookings. Sending one confirmation twice still gives three bookings.
- **Possible filters** · Choose a week for this owner's classes. The list has no class or venue names.
- **Optional detail** · A class breakdown could guide scheduling if class and capacity records become available.
- **Proposed readers** · The class owner, viewing only their own bookings.
- **Possible source** · The owner supplied a list of bookings first confirmed during one week.
- **Known gaps** · The way the live service records a first confirmation still needs a check.
- **Owner choice** · Yes

### dc02 · Booking completion rate

- **KPI ID** · B2
- **Rule version** · 1
- **Existing coverage** · Data missing
- **Why it matters** · How often do people finish a booking they start? A drop could prompt a form review.
- **What to track** · Compare distinct starts with those that reach confirmation within 24 hours.
- **Fictional example** · Imagine four attempts and two timely confirmations. The completion rate would be 50%.
- **Possible filters** · Choose the week the booking started. The owner's reporting week uses UTC.
- **Optional detail** · If starts become available, compare classes with enough attempts to interpret the difference.
- **Proposed readers** · The class owner, viewing their own classes.
- **Possible source** · The owner has confirmations. A linked record for each start is still needed.
- **Known gaps** · The current completion rate is unknown because the records omit starts.
- **Owner choice** · Yes

### dc03 · Visits to the booking form

- **KPI ID** · B3
- **Rule version** · 1
- **Existing coverage** · Unknown
- **Why it matters** · How often is the booking form opened? That could help explain low demand.
- **What to track** · Count each recorded opening of the booking form, including repeat openings.
- **Fictional example** · Imagine one visitor opens the form twice. That gives two views.
- **Possible filters** · Choose the form and reporting week. No view records were supplied.
- **Optional detail** · Compare views with starts if both become available for the same period.
- **Proposed readers** · The owner of the booking form.
- **Possible source** · Page-view records would supply the count.
- **Known gaps** · The owner supplied no page-view records. The number of views remains unknown.
- **Owner choice** · No

## Selected definitions (2)

### Bookings

#### dc01 · B1 · Weekly confirmed bookings

- **Rule version** · 1
- **Counting rule** · Count each booking once in the week of its first confirmation. Use Monday to Sunday in Coordinated Universal Time (UTC).
- **Purpose** · Compare weekly demand before adding sessions. Checking individual classes also requires their schedules and capacity.
- **Category** · Bookings
- **Eligible population** · Bookings for this owner's classes.
- **Period** · Monday through Sunday in UTC.
- **What to exclude** · Exclude other owners and repeated confirmations.
- **Time zone** · UTC, chosen by the owner in E1.
- **Selected filters** · Choose the week. Class, venue, and region are unavailable in E2.
- **Who can see it** · The class owner.
- **Display page** · Proposed page for the owner. Find the private booking summary and see who can open it.
- **Source** · The owner's confirmation list gives a booking number and date for each entry.
- **Fictional example** · Three different first confirmations in the same week count as 3 bookings.
- **Measurement gaps** · Confirm how the live service stores first confirmations before implementing this rule.
- **Detailed calculation** · Scope the history to the authenticated owner. Group by bookingKey and take the earliest confirmedAt. Count those first times within the UTC week, including its start and excluding the next Monday.
- **Source fields and access** · In E2, bookingKey identifies the booking and confirmedAt records confirmation. Verify owner scope and first confirmation against complete booking history.
- **Current tracking** · New measure. The booking list (E2) shows 3 confirmed bookings this week.
- **Confirmed notes** · The owner chose one reporting week and a private view for both selected KPIs.
- **Acceptance test** · Expect 3 for E2. Add a repeated booking, another owner's booking, and a June 8 booking. The count must stay 3.

**Draft implementation prompt**

> Attach booking-register.md for Cedar Classes, report version 4. Use dc01 · B1 · Weekly confirmed bookings · Rule version 1. Attach the Phase 1 approval recorded in STATUS.md or its project equivalent. Attach the Phase 2 decision that permits this local change for this rule and scope. If an attachment or permission is missing, ask for it before editing.
>
> Use the selected calculation, source, time zone, and exclusions in that entry. Population: Bookings for this owner's classes. Audience: The class owner. Display: Proposed page for the owner. Find the private booking summary and see who can open it.
>
> Change: On the server, select this owner's bookings by first confirmation time. Count each booking identifier once. Show the total and the week. Test: Expect 3 for E2. Add a repeated booking, another owner's booking, and a June 8 booking. The count must stay 3.

### Conversion

#### dc02 · B2 · Booking completion rate

- **Rule version** · 1
- **Counting rule** · Count each attempt once in its start week in Coordinated Universal Time (UTC). What percentage had a confirmation within 24 hours of starting? Wait 24 hours after the week ends.
- **Purpose** · Test the form if the rate falls. Compare weeks only when both have complete records.
- **Category** · Conversion
- **Eligible population** · Booking attempts for this owner's classes.
- **Period** · Start week in UTC, plus 24 hours to finish.
- **What to exclude** · Exclude retries and other owners' attempts.
- **Time zone** · UTC, chosen by the owner in E1.
- **Selected filters** · Choose the start week. Class and venue filters need more evidence.
- **Who can see it** · The class owner.
- **Display page** · Proposed page for the owner. Show results on the private booking summary. With approval, record when people start the public booking form.
- **Source** · A list of booking starts linked to confirmations is needed. The available list contains only confirmations.
- **Fictional example** · Two timely confirmations from 4 distinct attempts give 50%.
- **Measurement gaps** · The available records contain no attempts.
- **Detailed calculation** · Group eligible starts by distinct attempt within the UTC week. Count attempts with a linked confirmation from start through 24 hours later. Divide by eligible starts and multiply by 100. Wait until every attempt has its full follow-up.
- **Source fields and access** · Verify an attempt key, owner scope, start timestamp, and a confirmation linked to each completed attempt. E2 supplies no starts.
- **Current tracking** · Missing data. We cannot count attempts or match them to confirmed bookings.
- **Acceptance test** · With 4 attempts and 2 timely confirmations, expect 50%. If records are missing, show Unknown. If nobody started a booking, there is no rate.

**Draft implementation prompt**

> Attach booking-register.md for Cedar Classes, report version 4. Use dc02 · B2 · Booking completion rate · Rule version 1. Attach the Phase 1 approval recorded in STATUS.md or its project equivalent. Attach the Phase 2 decision that permits this local change for this rule and scope. If an attachment or permission is missing, ask for it before editing.
>
> Use the selected calculation, source, time zone, and exclusions in that entry. Population: Booking attempts for this owner's classes. Audience: The class owner. Display: Proposed page for the owner. Show results on the private booking summary. With approval, record when people start the public booking form.
>
> Change: After approval, keep the same attempt identifier for retries. Match confirmations to attempts. Divide completed attempts by all eligible attempts and multiply by 100. Test: With 4 attempts and 2 timely confirmations, expect 50%. If records are missing, show Unknown. If nobody started a booking, there is no rate.

## Excluded recommendations (1)

### dc03 · B3 · Visits to the booking form

- **Rule version** · 1
- **Owner chose No** · The owner wants to measure booking outcomes first.

Phase 1 stays open. Ask the owner to approve the PDF and register for report version 4. Get separate permission for app changes, commits, pushes, or deployment.
