# Industry-Style Capstone Delivery Plan

## Business scenario
A fictional multi-region retailer wants to understand sales growth, profit leakage, product performance, customer value and channel mix.

## Workstreams and deliverables
1. Business understanding: stakeholder questions, KPI definitions, scope and assumptions.
2. Data audit: schema, nulls, duplicates, invalid values, outlier review.
3. Python engineering: reproducible clean/transform pipeline and validation.
4. SQL: relational model, data loading, CTEs, joins, window functions and reconciliation.
5. Excel: raw-data review, PivotTable summaries, management workbook.
6. EDA/statistics: distribution analysis, correlations, hypothesis tests with assumptions and effect sizes.
7. Customer analytics: RFM features, K-Means segmentation, cluster profiling.
8. Forecasting: time-based train/test split, naive baseline comparison, MAE/RMSE/MAPE; avoid random split for time series.
9. Power BI: star schema, Date dimension, DAX measures, four dashboard pages.
10. Communication: executive summary, evidence-backed findings, limitations and recommendations.
11. Quality: pytest, SQL/Python/Power BI reconciliation, reproducible setup.
12. Portfolio: GitHub repo, screenshots, README, short demo and interview walkthrough.

## Acceptance criteria
- Pipeline runs from raw CSV to processed data and reports.
- No duplicate order IDs in the cleaned order-level dataset.
- Invalid zero-quantity rows are removed and missing categories are handled transparently.
- Revenue/profit totals reconcile across Python, SQL and Power BI.
- Dashboard filters work and measures are defined centrally.
- Forecast is evaluated on a holdout period and compared with a baseline.
- Customer clusters are described by measured characteristics, not arbitrary labels.
- At least five insights and three recommendations are supported by computed evidence.
- README clearly identifies the data as synthetic.

## Important honesty rule
This is a portfolio simulation, not evidence of work performed for a real company. Never claim actual revenue lift, cost savings or deployed business impact without real evidence.
