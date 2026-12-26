---
name: ga4-traffic-anomaly-investigator
description: Investigate a GA4 traffic or conversion anomaly: validate tracking first, then segment by channel, landing page, geography and device to find whether the change is real behaviour, a campaign effect, or broken measurement. Use when sessions, conversions or revenue suddenly spike or fall.
---

# GA4 Traffic Anomaly Investigator

Half of all analytics anomalies are measurement breaks, not marketing events.
Prove the data is trustworthy before explaining the behaviour.

## Workflow
1. **Pin the anomaly.** Metric, magnitude, exact start (hour if possible),
   and whether it is a spike, cliff or slope. Compare with the same weekday
   pattern, not just yesterday.
2. **Tracking validation.** Check tag firing on key templates, consent-mode
   changes, duplicate tags, cross-domain breaks, referral exclusions, bot/
   internal traffic filters, and recent site or tag-manager deploys. A
   conversion drop with stable sessions is usually tracking; both dropping
   together is usually traffic or consent.
3. **Segment.** Channel/source-medium, landing page, country, device, new vs
   returning. Find the smallest segment that explains most of the delta.
4. **External causes.** Campaign launches/pauses, budget exhaustion, PR or
   viral referral, seasonality, competitor or platform changes, site outages
   (corroborate with uptime/server logs).
5. **Verdict and actions.** State cause with evidence, quantify impact
   (sessions/revenue affected), list fixes (tracking repair, campaign change,
   annotation in GA4), and what to watch for the next 7 days.

## Verification
- Segment deltas reconcile with the total delta.
- A test conversion fires end-to-end after any tracking fix.
- The anomaly window is annotated so future comparisons are not poisoned.

## Pitfalls
- Data thresholds and sampling in GA4 can fake small-site anomalies; check
  identity/reporting settings before concluding.
- Consent-banner changes silently cut measured traffic while real traffic is
  unchanged.
- Blaming SEO for what a paused ad campaign did (and vice versa).
