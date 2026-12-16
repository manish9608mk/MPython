# Project 6: Cloud Cost Intelligence & FinOps Analytics

**Company:** CloudNova Technologies  
**Domain:** Cloud Computing / FinOps / Data Analytics  
**Level:** Intermediate to Advanced  
**Tools:** Python, Pandas, NumPy, Matplotlib  
**Dataset:** Synthetic AWS-style billing and infrastructure telemetry

---

## 1. Project Overview

CloudNova Technologies is a SaaS company that runs its applications on cloud infrastructure.

As the business grows, its cloud expenditure also increases. However, engineering teams need visibility into where the money is being spent, which resources are underutilized, and whether the monthly cloud budget is being exceeded.

This project develops a **Cloud Cost Intelligence and FinOps Analytics System** using Python and Pandas.

The system analyzes cloud billing data, resource utilization, service metrics, and team budgets to generate actionable insights for engineering and financial decision-making.

### Main Business Objective

**How can an organization reduce unnecessary cloud expenditure while maintaining application performance and infrastructure reliability?**

The project focuses on understanding cloud spending, detecting unusual cost increases, identifying potential optimization opportunities, and forecasting month-end expenditure.

---

## 2. Business Problems Solved

The project addresses the following real-world business problems:

1. **Cloud Cost Analysis:** Identify which cloud services consume the most money.
2. **Team-wise Spending:** Analyze expenditure across different engineering teams.
3. **Resource Utilization:** Identify potentially underutilized EC2 instances using CPU and memory metrics.
4. **Cost Anomaly Detection:** Detect unusual increases in daily cloud expenditure.
5. **Service Cost Efficiency:** Calculate the cost per 1,000 API requests.
6. **Budget Monitoring:** Compare team-wise expenditure against approved budgets.
7. **Month-End Forecasting:** Estimate the expected cloud bill using month-to-date spending.
8. **Cost Optimization:** Generate potential resource rightsizing recommendations.

---

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data cleaning, transformation, aggregation, and analysis |
| NumPy | Numerical calculations and statistical operations |
| Matplotlib | Data visualization |
| Jupyter Notebook | Interactive analysis and documentation |
| CSV | Input datasets and generated reports |

No machine learning framework is required for this project.

---

## 4. Dataset Description

The project uses five synthetic CSV datasets stored in `data/project_6/`.

| Dataset | Description |
|---|---|
| `cloud_billing.csv` | Daily cloud billing records, services, resources, and costs |
| `resource_inventory.csv` | Resource details, ownership, regions, and environments |
| `resource_utilization.csv` | Daily CPU, memory, network, and active-hour metrics |
| `service_metrics.csv` | Daily API requests and active users by service |
| `monthly_budgets.csv` | Monthly cloud budgets assigned to engineering teams |

### Dataset Characteristics

- Analysis period: January 1, 2025 – March 31, 2025.
- Currency: USD.
- Multiple cloud services and engineering teams.
- Missing ownership tags and duplicate billing records.
- Inconsistent service-name formatting.
- Invalid financial records for data-quality handling.
- Negative billing entries representing credits.

**Important:** All datasets are synthetic and created for educational purposes. They are not actual AWS billing records or invoices.

---

## 5. Project Workflow

The project follows an end-to-end data analytics workflow.

### Step 1: Data Loading and Inspection

- Load five CSV datasets using `pd.read_csv()`.
- Inspect dataset dimensions and data types.
- Analyze missing values and duplicate records.
- Understand the structure and granularity of each dataset.

### Step 2: Data Cleaning and Validation

- Remove duplicate billing line items.
- Convert date columns into datetime format.
- Convert financial values into numeric types.
- Identify and quarantine invalid billing records.
- Normalize inconsistent service names.
- Recover missing ownership information using resource inventory.
- Preserve legitimate negative billing credits.

### Step 3: Data Integration

- Combine billing records with resource inventory.
- Validate merge cardinality using `validate="many_to_one"`.
- Prevent accidental duplication of financial records.
- Enrich billing data with resource metadata.

### Step 4: Cloud Cost Analysis

Analyze cloud expenditure across:

- AWS services.
- Engineering teams.
- Cloud regions.
- Deployment environments.
- Monthly spending periods.

Use Pandas `groupby()`, `agg()`, and `pivot_table()`.

### Step 5: Service Cost Efficiency

- Combine daily service expenditure with API request metrics.
- Calculate cost per 1,000 API requests.
- Compare service spending against workload volume.

### Step 6: Cost Anomaly Detection

- Calculate daily cloud expenditure.
- Build a 14-day rolling median baseline.
- Calculate Median Absolute Deviation (MAD).
- Compute robust Z-scores.
- Flag unusually high spending days.
- Identify the services, teams, and resources contributing to anomalies.

### Step 7: Resource Utilization and Rightsizing

Analyze EC2 resource utilization using:

- Average CPU utilization.
- 95th percentile CPU utilization.
- Average memory utilization.
- 95th percentile memory utilization.
- Network traffic.
- Active hours.

Identify potential rightsizing candidates and estimate illustrative savings opportunities.

### Step 8: Month-End Spend Forecasting

Forecast date: **March 20, 2025**

Use the month-to-date spending run rate to estimate month-end expenditure.

Formula:

Projected Month-End Spend = (Month-to-Date Spend / Elapsed Days) × Total Days in Month

Compare projected expenditure against approved team budgets and identify teams that may exceed their budgets.

The forecasting process does not use future spending data to generate the forecast.

### Step 9: Executive Reporting

Generate stakeholder-ready reports containing:

- Cloud expenditure insights.
- Cost anomalies.
- Resource optimization opportunities.
- Budget monitoring.
- Month-end spending forecasts.
- Recommended engineering actions.

---

## 6. Key Pandas Concepts Covered

| Pandas Concept | Application |
|---|---|
| `read_csv()` | Loading datasets |
| `head()`, `info()`, `describe()` | Data inspection |
| `isna()` | Missing-value detection |
| `duplicated()` | Duplicate identification |
| `drop_duplicates()` | Duplicate removal |
| `to_datetime()` | Date conversion |
| `to_numeric()` | Financial data conversion |
| `merge()` | Combining multiple datasets |
| `groupby()` | Group-wise analysis |
| `agg()` | Multiple aggregations |
| `pivot_table()` | Monthly cost analysis |
| `assign()` | Feature creation |
| `rolling()` | Time-series analysis |
| `sort_values()` | Ranking expenditure |
| `to_csv()` | Exporting reports |

Additional concepts include:

- NumPy statistical calculations.
- Median Absolute Deviation.
- Robust Z-score anomaly detection.
- Percentile analysis.
- Run-rate forecasting.
- Financial data validation.
- Matplotlib visualization.

---

## 7. Project Directory Structure

```text
project_6_finops/
│
├── project_6_cloud_cost_intelligence_finops.ipynb
│
├── README.md
│
├── data/
│   └── project_6/
│       ├── cloud_billing.csv
│       ├── resource_inventory.csv
│       ├── resource_utilization.csv
│       ├── service_metrics.csv
│       └── monthly_budgets.csv
│
└── outputs/
    └── project_6/
        ├── billing_quarantine.csv
        ├── cost_by_service.csv
        ├── cost_by_team.csv
        ├── cost_by_region.csv
        ├── monthly_service_cost.csv
        ├── service_cost_efficiency.csv
        ├── cost_anomaly_report.csv
        ├── anomaly_drivers.csv
        ├── rightsizing_recommendations.csv
        ├── month_end_forecast.csv
        ├── forecast_evaluation.csv
        ├── executive_summary.md
        │
        └── figures/
            ├── spend_by_service_and_team.png
            └── daily_spend_anomalies.png
```

---

## 8. How to Run the Project

### Prerequisites

- Python 3.10 or later.
- pip package manager.
- Jupyter Notebook.

### Step 1: Clone the Repository

```bash
git clone https://github.com/manish9608mk/MPython.git

cd MPython/07_data_science/pandas/project/project_6_finops
```

### Step 2: Create a Virtual Environment (Recommended)

```bash
python3 -m venv .venv

source .venv/bin/activate
```

### Step 3: Install Dependencies

```bash
python -m pip install --upgrade pip

pip install pandas numpy matplotlib jupyter
```

### Step 4: Start Jupyter Notebook

```bash
jupyter notebook
```

### Step 5: Open the Notebook

Open:

`project_6_cloud_cost_intelligence_finops.ipynb`

Run all cells sequentially, starting from the first cell.

The notebook reads the datasets from `data/project_6/` and generates analysis reports inside `outputs/project_6/`.

---

## 9. Expected Deliverables

After successful execution, the project generates:

| Output | Business Purpose |
|---|---|
| Cost by Service | Find expensive cloud services |
| Cost by Team | Track team-wise expenditure |
| Cost by Region | Compare regional spending |
| Monthly Service Cost | Understand monthly cost trends |
| Service Cost Efficiency | Measure cost per 1,000 API requests |
| Cost Anomaly Report | Identify unusual spending |
| Anomaly Drivers | Investigate cost spikes |
| Rightsizing Recommendations | Identify resources for engineering review |
| Month-End Forecast | Estimate future monthly expenditure |
| Forecast Evaluation | Compare forecast with actual spending |
| Executive Summary | Communicate findings to management |

---

## 10. Important Assumptions and Limitations

1. The datasets are synthetic and do not represent actual AWS billing data.
2. All expenditure is represented in USD.
3. The forecasting approach uses a simple daily run-rate calculation.
4. The month-end forecast is based on data available through March 20, 2025.
5. The estimated 25% rightsizing savings is an illustrative assumption, not a guaranteed reduction.
6. Low resource utilization does not automatically mean that a resource should be stopped or downsized.
7. All optimization recommendations require engineering validation.
8. The project does not connect to or modify actual cloud infrastructure.

A production implementation would require integration with AWS Cost and Usage Reports (CUR), CloudWatch metrics, and appropriate resource ownership and billing metadata.

---

## 11. Future Enhancements

The current project can be extended into a production-oriented cloud cost analytics platform.

Potential enhancements:

- Integrate real AWS Cost and Usage Reports.
- Store billing exports in Amazon S3.
- Query large billing datasets using Amazon Athena.
- Automate daily data processing using scheduled ETL jobs.
- Build an interactive dashboard using Streamlit.
- Introduce automated budget alerts.
- Integrate cloud cost reporting into CI/CD workflows.
- Track actual savings after implementing optimization recommendations.

---

## 12. Learning Outcomes

By completing this project, the following skills are demonstrated:

- Practical Python and Pandas data analysis.
- Data cleaning and validation.
- Multi-dataset integration.
- Cloud expenditure analysis.
- Statistical anomaly detection.
- Infrastructure utilization analysis.
- Financial forecasting.
- Data visualization and reporting.
- Translating technical metrics into business recommendations.

---

## 13. Author

**GitHub:** [manish9608mk](https://github.com/manish9608mk)

**Repository:** [MPython](https://github.com/manish9608mk/MPython)

**Project Location:** `07_data_science/pandas/project/project_6_finops/`

---

**Project 6 — Cloud Cost Intelligence & FinOps Analytics**

*Turning cloud billing and infrastructure data into actionable engineering and financial insights.*
