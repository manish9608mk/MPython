# Cloud Cost Intelligence — Executive Summary

## 1. Project Overview

**Company:** CloudNova Technologies

**Analysis Period:** January 1, 2025 – March 31, 2025

**Forecast Date:** March 20, 2025

**Objective:** Analyze cloud expenditure, detect unusual
spending, identify underutilized resources, and forecast
month-end cloud costs.

---

## 2. Overall Cloud Spending

| Metric | Amount |
|---|---:|
| Total Net Spend (Jan–Mar) | $28,057.28 |
| March MTD Spend | $6,498.10 |
| Projected March Month-End Spend | $10,072.05 |
| Total March Team Budgets | $11,191.90 |

---

## 3. Key Business Findings

- **Highest Spending Service:** EC2

- **Highest Spending Team:** ml-platform

- **Daily Spending Anomalies:** 0

- **Potential EC2 Rightsizing Candidates:** 4

- **Estimated Monthly Savings Opportunity:** $263.31

- **Projected March Month-End Expenditure:** $10,072.05

---

## 4. Budget Monitoring

**Teams Projected to Exceed Budget:**

data-platform

---

## 5. Cost Anomaly Detection

**Detection Method:**

- 14-day rolling median
- Median Absolute Deviation (MAD)
- Robust Z-score threshold of 3.5
- Minimum 35% increase over baseline

**Detected Anomaly Dates:**

No anomalies detected using the selected thresholds.

These dates should be investigated to identify the services,
teams, and resources responsible for unexpected spending.

---

## 6. Resource Optimization

The analysis identifies EC2 instances with:

- Average CPU utilization below 15%.
- Average memory utilization below 45%.

These instances are potential rightsizing candidates.

The estimated savings are based on an illustrative 25% reduction
in their last 30-day expenditure.

All recommendations require engineering review before implementation.

---

## 7. Recommended Business Actions

1. Investigate the service and resource contributors behind
   detected spending anomalies.

2. Review underutilized EC2 instances and evaluate
   rightsizing opportunities.

3. Monitor team-wise cloud expenditure against approved budgets.

4. Investigate missing resource ownership tags.

5. Compare projected expenditure with actual month-end spending
   and improve forecasting assumptions.

6. Track realized savings separately from estimated savings.

---

## 8. Project Limitations

- The project uses synthetic AWS-style billing data.
- Rightsizing savings are estimates, not guaranteed savings.
- Month-end forecasting uses a simple daily run-rate approach.
- No actual AWS infrastructure is connected or modified.

---

## 9. Final Conclusion

The Cloud Cost Intelligence system provides a structured way
to understand cloud expenditure, investigate unusual spending,
identify resource optimization opportunities, and monitor
monthly budgets.

It converts raw cloud billing and utilization data into
actionable insights that can support engineering and
financial decision-making.