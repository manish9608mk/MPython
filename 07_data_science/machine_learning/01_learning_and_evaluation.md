# Machine learning reference

The six existing Pandas business projects already implement substantial numerical modeling and evaluation from scratch. These additions connect the same ideas to scikit-learn instead of replacing those implementations.

## Model families and assumptions

| Family | Typical use | Key considerations |
| --- | --- | --- |
| Linear/ridge/lasso regression | Continuous target | Linear representation, residuals, regularization, scaling |
| Logistic regression | Classification | Log-odds model, scaling, regularization, threshold |
| K-nearest neighbors | Regression/classification | Distance, feature scaling, high dimensions |
| Decision trees | Regression/classification | Nonlinear splits, depth, minimum leaf size, overfitting |
| Random forests | Ensemble of trees | Bagging, random feature subsets, variance reduction |
| Gradient boosting | Sequential additive models | Learning rate, depth, number of stages, validation |
| SVM | Margin-based classification/regression | Kernel, C, gamma, scaling |
| Naive Bayes | Probabilistic classification | Conditional independence approximation |
| K-means | Cluster discovery | Scaling, initialization, k, spherical-cluster bias |
| DBSCAN | Density-based clustering | Epsilon, minimum points, varying-density limitation |
| PCA | Linear dimensionality reduction | Variance directions, scaling, not supervised feature selection |

A model minimizes a training objective, which may differ from the metric used to make decisions. L1 encourages sparse coefficients; L2 shrinks coefficients. More complex models can reduce bias but increase variance. Compare against a meaningful simple baseline, not just another complex model.

## Validation

- Split before fitting imputers, scalers, encoders, feature selectors or PCA. Put them inside a Pipeline to fit separately in each training fold.
- IID classification: stratified splits can preserve label proportions. Repeated entities: group-aware splits avoid putting the same entity on both sides. Forecasts: chronological splits, with an appropriate gap for label/feature availability.
- Use training folds for fitting and validation folds for tuning. Keep a final test set untouched until the model and decision policy are fixed. Nested CV can estimate the full tuning procedure when a separate test set is limited.
- Fit resampling/class-balancing steps only inside training folds. Accuracy can hide rare-class failure; compare precision, recall, F1, ROC-AUC and average precision with class prevalence and costs in mind.
- A probability threshold is a decision rule. Choose it on validation data, not on the final test set. Calibration evaluates probability reliability, not only ranking.
- Regression: MAE is typical absolute error; RMSE emphasizes large errors; R-squared compares squared residuals with a mean baseline and may be negative. MAPE is problematic around zero.
- Clustering: inertia decreases as k grows; silhouette assesses cohesion/separation, not business usefulness. Check stability and domain relevance. Cluster IDs are arbitrary labels.

## Lifecycle

Define data and prediction timestamp, establish schema checks, train a baseline and candidate, record split/seed/metrics, validate on future or unseen entities, review subgroup errors and limitations. Save versioned training metadata and artifacts only when needed. Never load pickle/joblib artifacts from an untrusted source: deserialization can execute code. ONNX or reviewed safe formats may be appropriate depending on the estimator. Do not promise cross-version compatibility.

Monitor input schema/missingness, drift, delayed labels, calibration, service latency and outcomes after deployment. Drift alone does not prove accuracy loss; retrain only with appropriate validation. Keep rollback and privacy plans. This library does not deploy models or use real personal data.

Runnable examples: [classification pipeline](02_classification_pipeline.py), [regression and time splits](03_regression_and_splits.py), [clustering and PCA](04_clustering_and_pca.py).

Official references: https://scikit-learn.org/stable/common_pitfalls.html and https://scikit-learn.org/stable/modules/cross_validation.html
