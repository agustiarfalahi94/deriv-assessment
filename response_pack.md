# Payments Routing Incident — Response Pack
**Prepared for:** Head of Data Analytics
**By:** [Your name], Data Analytics
**Date:** Monday, 27 June 2026 window · drafted 09:00, for 13:00 cross-functional review

---

## Reference: Verified Data Facts
*(Objective cross-table findings — the evidence base for every section below. Not part of the submitted narrative; working reference.)*

**Scope of the change:** New routing logic went live for **card payments in UAE & KSA only**. In the sample, `route_version = new` covers 10 of 12 attempts; only PA001 and PA012 are on `old`.

**Three customers carry all the signal (corroborated across ≥2 tables):**

| Customer | Attempt evidence | Ledger | Watchlist | Ticket | Read |
|---|---|---|---|---|---|
| **C105** | PA006 (11:41) + PA007 (11:44) — same plan (monthly_basic $29), same device D9005, **3 min apart**, both `approved`, both `new` route | L005 **settled** + L006 **settled** → charged twice | `duplicate_payment_pattern`, medium | T001 "charged twice within minutes on same device" | **Real double charge** |
| **C104** | PA005 (10:22) annual_premium **$399** (largest ticket), `approved`, `new` route, device D9004 | L004 **pending** — not settled | `prior_chargeback`, **HIGH** | T002 "approved but order not confirmed" | **Approved but unsettled + high chargeback risk** |
| **C102** | PA002 (09:35) `declined` do_not_honor → PA004 (10:09) `approved`, both monthly_basic $29, `new` route | only L003 (PA004) settled; declined attempt correctly has no posting | — | T003 "first failed, second succeeded, will both settle?" | **Benign retry — correct behavior, just needs reassurance** |

**Two facts that shape the diagnosis:**
1. **Reconciliation is largely intact** — every `approved` attempt has a matching ledger entry. The *only* settlement gap is C104's single **pending $399**. So this is not mass reconciliation breakage; it's targeted.
2. **C111** (watchlist: `stolen_card_report`, HIGH) has **no successful attempt** in the window → supports arguing the "rising chargebacks" are **operational/self-inflicted** (double charges + stuck settlements), **not third-party fraud**.

---

## 1. Incident Triage Summary

Two issues stand out this weekend. Both surfaced only after the new card routing went live in UAE & KSA, and both are corroborated across multiple systems (payments, ledger, watchlist, support) rather than resting on a single data point.

**Issue A — Customers are being charged twice on the new route.**
Customer C105 has two separate approved payments for the *same plan*, on the *same device*, **three minutes apart** (11:41 and 11:44), and **both settled** in the ledger. This is not a display glitch — money moved twice. It is independently confirmed by the Risk watchlist (`duplicate_payment_pattern`) and a support ticket ("charged twice within minutes on same device").
- **Type:** **Both** — a real business problem (a customer was genuinely double-charged), most likely *caused by* the new routing logic retrying an attempt and creating a second successful charge.
- **Confidence:** **High.** Three independent systems tell the same story, and the timing/device pattern points to an automated retry rather than the customer trying twice.
- **Check first (next 2 hours):** Query the *full* weekend population (not just the sample) for any customer with two or more settled payments for the same plan within a short window on the new route. This tells us whether C105 is isolated or the tip of a pattern — and sizes the refund/chargeback exposure.

**Issue B — A high-value approved payment is stuck unsettled on a high-risk customer.**
Customer C104's $399 annual payment (the largest ticket in the window) shows as *approved* on the payment side but sits **pending** in the ledger, and the customer has already raised a ticket that their "order was not confirmed." This customer is also flagged HIGH risk with a *prior chargeback*.
- **Type:** **Both** — a data/reconciliation problem (approved but not settled, so revenue and order status disagree) *and* a real business risk (our biggest single payment, on a customer with a history of disputing).
- **Confidence:** **Medium-high.** The pending status could still be a genuinely in-flight settlement, but combined with the "order not confirmed" ticket and the prior-chargeback flag, it is too risky to assume it will resolve itself.
- **Check first (next 2 hours):** Confirm whether L004 is genuinely mid-settlement or truly stuck, and scan for any *other* approved-but-unsettled entries in the weekend window so Finance knows the true gap between approved and settled revenue.

*Note for the room:* the "rising chargebacks" concern is more likely **operational and self-inflicted** (double charges and stuck settlements generating disputes) than third-party fraud — the one stolen-card account on the watchlist (C111) has **no successful payment** in this window at all.

---

## 2. Prioritised Action Plan

Priority logic: **fix the root cause first.** If we only treat the customers already affected, the new route keeps producing fresh victims until the underlying defect is stopped. So Product leads, containment and customer care follow immediately behind, and Finance/Risk quantify and classify in parallel.

| # | Owner/Team | Action | Why it matters now | Evidence from data | Expected outcome by EOD |
|---|---|---|---|---|---|
| 1 | **Product / Payments** | Investigate and contain the new card-routing logic in UAE/KSA — specifically whether a retry can create a *second successful* charge. Add a duplicate-charge guard or pause the retry path pending root cause. | Until the mechanism is stopped, every new card payment on the route is at risk of double-charging. This is the source of the problem, not a symptom. | C105: two approved + settled payments, same plan, same device (D9005), 3 min apart, both on `new` route (PA006/PA007 → L005/L006). | Root cause identified; a guardrail or targeted pause in place so no *new* double charges can occur. |
| 2 | **Customer Support** | Proactive outreach today to the affected customers: refund/resolve C105's duplicate, reassure C104 on the pending $399, and reassure C102 that only one charge went through. | These customers are already contacting us and are the most likely to escalate to chargebacks if we stay silent. | Tickets T001 (C105 duplicate), T002 (C104 pending), T003 (C102 retry confusion). | All three contacted; chargebacks and public complaints pre-empted before they're filed. |
| 3 | **Finance** | Reconcile approved-vs-settled for the full weekend window; resolve C104's pending $399 (L004) and confirm no other approved payments are stuck unsettled. | Finance's "approved deposits look low" concern is really a settlement-visibility gap. We need the true approved-vs-settled number before the review. | Every approved attempt has a ledger entry *except* the visibility gap on L004 (pending $399); all others settled. | A clean approved-vs-settled reconciliation for the window; the settlement gap quantified and, where possible, cleared. |
| 4 | **Risk & Fraud** | Classify the chargeback trend: confirm whether it is genuine third-party fraud or operational duplicates/stuck settlements caused by the routing change. | Risk is unsure if this is fraud or a tracking issue. Mislabelling it as fraud would trigger the wrong (heavier) controls and hurt good customers. | Watchlist hits (C104 prior_chargeback, C105 duplicate_pattern) map to *operational* issues; the one stolen-card account (C111) has **no successful payment**. | A clear verdict — "operational, not fraud" — with the specific customers/patterns behind the trend. |
| 5 | **Data Analytics (me)** | Run a full-population dedup + reconciliation query across payment_attempts ↔ ledger for the weekend: (a) same customer/plan settled more than once in a short window, (b) approved-but-unsettled. | The sample shows both patterns on 3 customers, but the review needs the true count and dollar exposure across all traffic, not just examples. | Both patterns confirmed in sample (C105 duplicates; C104 unsettled) — extend to the full window. | A decision-ready number by 13:00: how many customers and how much revenue are affected by each pattern. |

---

## 3. Customer Communication Recommendation

Three customers should be reviewed for proactive contact today. Two need action now; the third looks alarming but is actually fine, and the right move is calm reassurance — not treating it as an incident.

**Customer C105 — contact now (highest priority)**
- **Plain-language issue:** They were genuinely charged twice for the same plan within three minutes on the same device, and both charges went through.
- **Safest handling:** Reach out proactively, apologize, confirm we've spotted the duplicate, and refund the second charge without making them chase it. Do not wait for them to prove it.
- **Risk if nothing today:** They are already flagged for a duplicate-payment pattern and have logged a ticket — a chargeback and a public complaint are the likely next steps, which cost far more than the $29 refund.

**Customer C104 — contact now**
- **Plain-language issue:** Their $399 annual payment was approved, but the order was never confirmed on our side, so from their view they've paid and received nothing.
- **Safest handling:** Tell them we can see the payment and the order is being processed, give a clear timeline, and internally prioritise clearing the stuck settlement. Avoid promising a refund until Finance confirms the settlement state.
- **Risk if nothing today:** This is our largest single payment *and* a customer with a prior chargeback. Silence on a $399 "paid but nothing happened" is the classic trigger for a dispute we would almost certainly lose.

**Customer C102 — wait / light reassurance only**
- **Plain-language issue:** Their first attempt was declined and the second succeeded. They are worried they'll be charged twice — but only the successful payment settled; the declined one never posted.
- **Safest handling:** A short, reassuring reply confirming only one charge ($29) went through and the failed attempt will not settle. No refund, no escalation.
- **Risk if nothing today:** Low. The only real risk is that unmanaged confusion leads them to raise an unnecessary chargeback — a brief message removes that entirely.

*Why these three (and why C102 over an invoice request like C108):* C105 and C104 are where real money and real dispute risk sit. C102 is included deliberately to show the difference between a genuine double-charge and a normal retry — treating them the same would waste effort and needlessly alarm a customer who was handled correctly.

---

## 4. Review Meeting Memo (for 13:00)

**What we think happened.** The new card-routing change in UAE & KSA introduced two related problems. First, a retry in the new logic can create a *second successful charge* — one customer (C105) was demonstrably charged twice for the same plan, three minutes apart, both settled. Second, some approved payments are not settling cleanly — a $399 payment (C104) is approved but stuck pending, so revenue and order status disagree. The "rising chargebacks" that Risk flagged are best explained as **operational fallout from these two issues, not third-party fraud** — the one stolen-card account on the watchlist never transacted successfully this weekend.

**What is still uncertain.** We have confirmed the patterns on a small sample. We do *not* yet know how many customers are affected across the full weekend population, or the total revenue exposure — the reconciliation/dedup query (Action 5) will answer this before or shortly after this meeting. We also don't yet know whether C104's pending settlement is genuinely stuck or simply slow.

**Main business risk in the next 24 hours.** Avoidable chargebacks from double-charged and "paid-but-nothing-happened" customers — several of whom are already on the Risk watchlist or have logged tickets — plus reduced confidence in weekend revenue numbers until settlement is reconciled. These are reputational and financial costs we can largely prevent by acting today.

**Decision we want stakeholders to make today.** **Keep the new route live, but ship a duplicate-charge guardrail today and reconvene at end of day** with the full-population numbers before deciding on any rollback. This stops new harm immediately without over-reacting to a small sample: the evidence clearly shows a defect worth containing, but not yet enough scale to justify a full rollback and its own operational disruption. If the EOD numbers show the pattern is widespread, we escalate to a partial or full rollback then.

---

## 5. Monitoring Recommendation *(should-attempt)*

Three operational alerts that would have surfaced this incident within minutes instead of over a weekend.

1. **Duplicate Successful Charge alert**
   - **Trigger:** The same customer (or device) has **more than one settled payment for the same plan within a short window** (e.g. 15 minutes).
   - **Owner:** Payments Operations, with a copy to Risk & Fraud.
   - **Why it would have helped:** This is exactly the C105 pattern — it would have fired at 11:44 and flagged the double charge before the customer had to.

2. **Approved-but-Unsettled aging alert**
   - **Trigger:** A payment marked **approved** has **no matching settled ledger entry after N minutes** (excluding legitimately pending flows).
   - **Owner:** Finance, with a copy to Customer Support for high-value items.
   - **Why it would have helped:** C104's $399 would have aged past threshold and been caught proactively, protecting both revenue visibility and a high-risk customer relationship.

3. **Approval / settlement rate by route_version**
   - **Trigger:** A drop in approval or settlement rate for `new` route versus `old`, segmented by country and payment method.
   - **Owner:** Product/Payments and Data Analytics.
   - **Why it would have helped:** It turns "Finance thinks deposits look low" into a measured, attributable signal — and would flag any routing regression at the population level, not one ticket at a time.

---

## 6. Assumptions & Limitations *(should-attempt)*

The conclusions above rest on a small sample. The most important gaps, and how each could change the recommendation:

- **Full population size and rates are unknown.** We reasoned from 12 attempts. If the full weekend data shows double charges are widespread, Option B (keep live + guardrail) should escalate to a partial or full rollback immediately.
- **No defined "normal" settlement time.** We treated C104's pending status as concerning, but without a settlement SLA it *could* be routine. If pending-for-minutes is normal, C104 becomes a communication task rather than a reconciliation failure.
- **No renewal / intentional-retry flag.** We assumed C105's two charges are an error. If there were a legitimate documented renewal or manual retry, the "duplicate" reframes as expected behavior — but the same-device, 3-minute timing and the matching watchlist/ticket make this unlikely.
- **Only two old-route rows.** We can't cleanly baseline new-route performance against old, so approval-rate comparisons are directional, not conclusive.
- **No dispute/chargeback outcomes yet.** We're predicting chargeback risk, not observing it. If early disputes are already landing, the urgency (and the case for rollback) rises sharply.

---

## 7. Route Rollout Recommendation *(stretch)*

**Recommendation: Partial rollback / contain — keep the new route live but disable or guard the retry path for card in UAE/KSA today, and decide on a fuller rollback at end of day once the population numbers are in.**

- **The defect is real and customer-harming.** C105 was double-charged and both charges settled — this is money wrongly taken, not a cosmetic issue, so doing nothing is not an option.
- **But the evidence is not yet at rollback scale.** We have confirmed the pattern on a handful of customers in a 12-row sample; a full rollback is itself disruptive and shouldn't be triggered before we know the true blast radius.
- **The harm is concentrated in one path.** The double charges trace to the retry behavior on the new route, so we can neutralise most of the risk by guarding that specific path rather than reverting everything.
- **Approval performance otherwise looks healthy.** 10 of 12 attempts approved, and the two declines are issuer-side (`do_not_honor`, `insufficient_funds`), not routing failures — a full rollback would sacrifice a working improvement to fix a narrow defect.
- **It's not a fraud problem.** The one stolen-card watchlist account never transacted; treating this as fraud and reverting on those grounds would be the wrong diagnosis.
- **Reversibility favors containment.** A guardrail can ship today and be lifted quickly; a full rollback-and-reinstate cycle is slower and riskier to sequence under time pressure.
- **Stakeholder impact is balanced.** Finance gets settlement visibility restored, Risk gets the operational (not fraud) verdict, Support gets no *new* affected customers, and Product keeps the routing improvement while fixing the flaw.
- **Clear escalation trigger.** If the EOD full-population query shows the duplicate or unsettled patterns are widespread, escalate to a full rollback immediately — the decision stays evidence-driven, not sentiment-driven.
