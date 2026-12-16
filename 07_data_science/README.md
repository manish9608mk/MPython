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

## Manual execution

Use separate virtual environments for NumPy, Pandas
and Machine Learning.

Activate the relevant environment and install only
the libraries required by the current exercise.

Run Python scripts individually and select the corresponding
virtual environment as the Jupyter notebook kernel.

Run Pandas projects 1-5 from pandas/project/.
Run FinOps from pandas/project/project_6_finops/.

Preserve the original datasets and relative file paths.

Local verification: four NumPy notebooks, six Pandas
project notebooks and three scikit-learn practical scripts
executed successfully.

The notebook verification used temporary copies where needed
to protect original tracked datasets and figures.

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
