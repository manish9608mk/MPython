# Data Science and Analytics

[Back to the roadmap](../README.md)

## Reference index

| Area | Existing material | Additional reference |
| --- | --- | --- |
| NumPy | [Theory and projects](numpy/) | [Memory, views, numerical stability, linear algebra](numpy/theory/13_memory_and_numerical_stability.py) |
| Pandas | [15 chapters and six business projects](pandas/) | [Validated data pipeline and reconciliation](pandas/theory/16_validated_data_pipeline.py) |
| Visualization | [Matplotlib, Seaborn, EDA and model plots](pandas/theory/15_visualization_basics.ipynb) | Retained; no duplicate plotting project |
| Statistics | [Existing A/B experiment project](pandas/project/project_5_ab_test_analysis.ipynb) | [Probability, variance, bootstrap and exact randomization](statistics/01_probability_and_inference.py) |
| Machine learning | Existing NumPy logistic/ridge regression, PCA, K-means, temporal evaluation | [Model families, evaluation and lifecycle](machine_learning/01_learning_and_evaluation.md) |
| Scikit-learn | New dedicated examples | [Classification and grid search](machine_learning/02_classification_pipeline.py), [regression and time/group splits](machine_learning/03_regression_and_splits.py), [PCA, K-means, DBSCAN](machine_learning/04_clustering_and_pca.py) |

## Verify only the new additions

From this phase, Python 3.10+:

    python3 verify_new_lessons.py

Default mode checks syntax/layout and the standard-library statistics lesson. If an existing isolated Python environment already includes NumPy and pandas, reuse its interpreter:

    /tmp/mpython-phase05-apps/bin/python verify_new_lessons.py --arrays

The path above is an example from the local verification workflow; use your own environment if it differs. Do not install anything globally. If scikit-learn is already available in that environment, add --ml (which also runs the array checks). If not, and you want to run ML verification, install only the missing dependency inside the existing compatible virtual environment:

    /tmp/mpython-phase05-apps/bin/python -m pip install --no-cache-dir 'scikit-learn>=1.5,<2'
    /tmp/mpython-phase05-apps/bin/python -m pip check
    /tmp/mpython-phase05-apps/bin/python verify_new_lessons.py --ml

The ML dependency is optional; no package installation is initiated by the verifier. It uses synthetic data, small sample sizes and single-process model selection; no downloads, cloud calls, persisted models or generated datasets. Numerical library thread counts are limited for the new labs. The six original business notebooks are not rerun by this verifier. Their earlier cleanup verification is separate. Existing requirements are unchanged. Model monitoring, deployment, feature stores and distributed training are reference topics, not implemented production systems.

[Official scikit-learn documentation](https://scikit-learn.org/stable/) · [NumPy copies and views](https://numpy.org/doc/stable/user/basics.copies.html)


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
