# Compact KPI register

Start the register in Phase 1. Record each applicable KPI as a proposal with a stable ID and rule version. In Phase 2, update the same register as the owner reviews each rule. At the top, enter the app, scope, baseline version, evidence date and shared settings such as the time zone.

## Describe each recommendation

Show owners a short view of the same draft. Use **Question · Result and period · Your choice · Next step**. For example, “How many bookings did we confirm? · 3 this week · Yes · Check the booking list.” Label fictional results. Keep the evidence table private. Explain permitted details when asked.

Use one row per recommendation in the evidence table. Group rows by goal when useful. Replace the fictional example.

| KPI ID · rule · name | What counts and why | Period | App or code evidence, source and baseline value | Feasibility and smallest change | Acceptance check | Owner decision |
| --- | --- | --- | --- | --- | --- | --- |
| B1 · v1 · Confirmed bookings (fictional) | Count each booking once at first confirmation. Use the count to plan staffing. | Daily, UTC | The confirmation handler writes the booking key, first confirmation time and state to booking history. The live daily total is Unknown. Only fictional records were supplied. | Measurable now for the complete fictional day. No collection change for that scope. | Two confirmations for the same booking and one open draft give one confirmed booking. | Ready for review |

Give evidence references safe for the reader. State the counted unit, the source of record, any eligible population or exclusion that affects the count, and the complete period the source covers. A field name alone does not establish coverage. Use the [three feasibility labels](selection.md#compare-expected-measures-with-current-kpis) exactly. Record the smallest collection change as *None* when existing records suffice.

If a value is available, label the result and the evidence that verified it. Otherwise write **Unknown**, including what is missing. The expected result in an acceptance check is an example until tested. A missing source can have a proposed acceptance check.

## Keep the decision history

For [starter sets](starter.md), save the exact lists shown, the reply, the included IDs and their versions. Track each rule's confirmation separately from the initial set choice. Keep other candidates outside the set unless the owner explicitly declined or deferred them.

Keep the stable card ID where one exists, the permanent KPI ID, and its rule version. In Phase 2, record approved definitions, declines, deferrals or open choices. Preserve the wording and scope of earlier decisions. A missing feature is a Phase 1 screening result. A decline is an owner's decision.

Update the draft during discussion. At a meaningful approval or rule revision, save the completed version. Preserve original rules and approvals for earlier periods. Link recorded decisions and implementation steps to the [short plan and decision log](review.md).

An owner can try a suggestion, hide a card or remove it from the sample. Keep the recorded choice until the owner confirms a change. [Match new proposals and missing cards](phase-6.md#build-the-sample) before connecting the dashboard.

## Keep the page history

For [maintenance](phase-7.md#save-the-review), map each page, action and source alias to its evidence version and KPI IDs. Record which changed, what stayed the same and where the next check belongs. Keep prior versions and owner decisions. Flag an old card when its source disappears. Do not record a missing page as an owner decline.

## Record details when they matter

For a percentage, give both counts and the eligible denominator. For a duration, give start, finish, and how incomplete attempts appear. For a historical measure, give the first and last dates with adequate coverage. For a breakdown, identify who may see it. For a selected display change, name its page and audience. Include these details only when they affect the definition or requested work.

A source can verify one part of a rule while another remains Unknown. Keep the type of evidence with the result. For example, a test record can verify duplicate handling. Production totals need independent evidence for the same environment, rule, audience and period.
