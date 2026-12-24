# Agensi listing draft — Corporate-Baddie Decision Analyst

This document is creator-side submission copy. It is not included in the buyer's skill ZIP.

## Listing name

Corporate-Baddie Decision Analyst

## One-line summary

Turn a business CSV into reproducible metrics, segment comparisons, anomaly signals, and a practical decision brief with optional cited market context.

## Description

Stop guessing why a business metric changed. Corporate-Baddie Decision Analyst helps your agent investigate a business CSV and turn it into a clear, evidence-led brief.

It profiles missing values and duplicate rows, calculates descriptive statistics, flags unusual values for review, and can aggregate a numeric metric by a category such as region or product. When public context could change the conclusion, it can use an Agensi-connected Exa research tool after showing you the proposed query and getting your approval.

The report separates verified calculations from hypotheses, external context, and unknowns. It explains what the data supports, what it does not support, and what to investigate next.

### Included

- Local Python CSV profiler with no third-party dependencies.
- Missing-value, duplicate-row, descriptive-statistics, and IQR anomaly checks.
- Optional category-level count, sum, mean, and median summaries.
- Evidence-led decision brief structure.
- Optional cited external research through the buyer's Agensi connection.

### Requirements

- A connected Agensi-compatible agent.
- Python 3.10+ and permission to run a local script for CSV analysis.
- A user-selected CSV file.
- Agensi Exa research tool and buyer approval only when external context is requested.

### Known limitations

- CSV only; Excel files must be exported to CSV first.
- No database/SQL integration, forecasting, causal inference, or automated financial modelling.
- IQR outliers are review signals, not proof of errors or causes.
- External research is limited to non-sensitive queries; raw or confidential dataset records are never sent to research tools.
- Results depend on the quality, definitions, coverage, and currency/units of the supplied dataset.

## Demo prompt

"Use the included sample_sales.csv. Compare revenue by region, inspect data quality and unusual values, and write a decision brief. Separate calculations from hypotheses and explain what cannot be concluded from this dataset."

## Suggested categories

1. Business & Operations
2. Research & Analysis

## Suggested tags

business analysis, data analysis, CSV, revenue analysis, decision intelligence, market research, executive reporting, evidence-based recommendations

## Suggested launch price

**$5 one-time**, then review after the first 10–20 genuine uses.

Rationale: this is a focused, single-purpose workflow rather than a hosted SaaS product. Keep it accessible while gathering real usage feedback. Do not promise ongoing data processing or support unless you intend to provide it.

## Creator QA checklist

- [ ] Test the uploaded ZIP in a connected Agensi agent.
- [ ] Confirm the agent can run the bundled script from Agensi's temporary-file execution model.
- [ ] Confirm the Exa tool is detected and the buyer sees the tool cost before approval.
- [ ] Verify citations point to source pages and support the exact claims.
- [ ] Confirm the skill never sends raw or confidential dataset records externally.
- [ ] Review listing preview, category, tags, price, and known limitations.
- [ ] Verify India creator KYC and payout eligibility before enabling paid sales.
- [ ] Submit only after the live preview matches the actual tested behavior.
