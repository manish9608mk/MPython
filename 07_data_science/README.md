# Data Science and Analytics

[Back to the roadmap](../README.md)

## Topics

- [numpy](numpy/)
- [pandas](pandas/)

Run each example from its original project folder. Use its own dependency file when present. See [environment setup](../MIGRATION.md).

The [Pandas projects](pandas/project/) retain their shared `data/` and `figures/` directories. Start Jupyter in `pandas/project/` for projects 1–5, and in `pandas/project/project_6_finops/` for FinOps. NumPy examples remain under `numpy/`.

## Reproducible project outputs

The five main Pandas project notebooks generate their cleaned datasets, feature tables, predictions and reports when run from `pandas/project/` (use Run All from the beginning). These specific generated CSV outputs are ignored by Git to keep the repository lean. Raw input datasets, notebooks, figures and FinOps files remain tracked. The outputs are recreated in their original locations; do not delete input datasets or skip the earlier notebook cells.

- `pandas/project/data/project_1_customer_churn_predictor/call_list_top.csv`
- `pandas/project/data/project_1_customer_churn_predictor/customers_clean.csv`
- `pandas/project/data/project_1_customer_churn_predictor/features_test.csv`
- `pandas/project/data/project_1_customer_churn_predictor/features_train.csv`
- `pandas/project/data/project_2_food_delivery_eta_predictor/orders_clean_features.csv`
- `pandas/project/data/project_2_food_delivery_eta_predictor/test_predictions.csv`
- `pandas/project/data/project_3_retail_demand_forecasting/daily_features.csv`
- `pandas/project/data/project_3_retail_demand_forecasting/policy_comparison.csv`
- `pandas/project/data/project_4_customer_segmentation_rfm/customer_features.csv`
- `pandas/project/data/project_4_customer_segmentation_rfm/customer_segments.csv`
- `pandas/project/data/project_4_customer_segmentation_rfm/segment_profile.csv`
- `pandas/project/data/project_5_ab_test_analysis/analysis_table_valid_users.csv`
- `pandas/project/data/project_5_ab_test_analysis/cuped_gains.csv`
- `pandas/project/data/project_5_ab_test_analysis/decision_checks.csv`
- `pandas/project/data/project_5_ab_test_analysis/novelty_by_period.csv`
- `pandas/project/data/project_5_ab_test_analysis/segment_results.csv`
