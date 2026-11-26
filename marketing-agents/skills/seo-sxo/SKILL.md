---
name: seo-sxo
description: Search Experience Optimization (SXO). Diagnose where an organic search journey breaks, from query and result to landing page and completed action, then design a measurable fix.
role: Digital Marketing
collection: SEO
triggers: search experience optimization,search experience,SXO,organic landing conversion,search-to-conversion
---

# Search Experience Optimization (SXO)

## Method

1. **Scope the journey.** Take a landing URL or template, priority query cluster, locale, device, and intended user task. Agree on a next action appropriate to the intent: finding an answer, comparing options, signing up, requesting a demo, or buying. Use available Search Console query/page data, a dated search results sample, landing-page analytics, and page or form evidence. If inputs are missing, audit what is visible and state what would validate each hypothesis.
2. **Find the earliest evidenced break.** Trace query intent → displayed title and snippet → landing-page promise → key information or proof → next action → confirmation. If visibility is weak, check index eligibility and query/page fit before prescribing a conversion change. If impressions are healthy but CTR is weak, compare like-for-like query, device, market, position and result layout before changing the snippet. If clicks arrive but users stall, check whether the page delivers what the result promised, especially on mobile. If users start but do not finish, inspect the form or checkout, errors, requirements, accessible labels, and whether success is actually tracked. Do not infer a cause from one metric.
3. **Choose one fix to test first.** Prefer the smallest change addressing the biggest evidenced break: clarify a misleading title, answer the query earlier, surface credible proof or a useful next step, or remove a verified completion blocker. Use field Core Web Vitals where available; label lab observations separately. Rank changes by affected traffic, evidence, likely task impact, effort, and risk. Fix broken experiences and instrumentation before optimizing rates. Use only authorized analytics and redacted evidence; use a test environment or test data for submissions.
4. **Define a decision rule.** State the baseline dates, segment, primary metric and denominator, minimum worthwhile lift, guardrails, and review window. For snippet changes, use search CTR (clicks / impressions) within the relevant segment. For landing changes, use eligible organic landing sessions with the intended successful action / eligible organic landing sessions, or a clearly defined action-specific rate. Verify the event fires on success rather than button click; for leads, include sales-accepted quality where available. Prefer a controlled test when feasible. For low traffic or pre/post measurement, note seasonality, ranking and traffic mix, concurrent changes, and uncertainty.

## Deliverable

- A query-to-action map: query cluster and intent, market/device, observed search promise, landing URL, intended action, evidenced break, source and sample, and confidence.
- A short prioritized backlog with owner, effort and validation. For the top fix, supply exact proposed copy or an acceptance criterion, the test design and decision rule, and a rollback or follow-up condition.
- If analytics are missing, label findings as observations or hypotheses and specify the smallest export or event check needed next. Do not fabricate a baseline, uplift, or conversion count.

## Review

Keep Search Console impressions and clicks distinct from analytics sessions and key events. Compare at shared aggregate dimensions such as landing page, date and device when available; do not attribute individual conversions to Search Console queries. Do not treat bounce rate or dwell time as direct ranking signals. Check that informational pages still answer the task, and that changes do not harm accessibility, indexability, or lead quality. Recommendations require human review before publishing or modifying tracking.

Sources: [Search Console Performance report](https://support.google.com/webmasters/answer/7576553?hl=en), [Google Analytics key events](https://support.google.com/analytics/answer/13965727?hl=en), and [Web Vitals](https://web.dev/articles/vitals).
