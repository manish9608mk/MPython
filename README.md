# MPython

My Python learning journey from fundamentals to advanced topics, with hands-on practice, projects, and real-world development tools.

## Learning roadmap

Start with [the overview](00_overview/), then follow the seven learning phases:

| Phase | Topics |
| --- | --- |
| [Python Fundamentals](01_python_fundamentals/) | basics, list, tuples, sets, dictionary, conditionals, loops |
| [Advanced Python](02_advanced_python/) | functions, oop, decorators, file handling, exception handling, json |
| [Databases and APIs](03_databases_and_apis/) | sqlite, rest api, mongodb, postgresql |
| [Development Tools](04_development_tools/) | virtual environment, python tools, git and github |
| [Application Development](05_application_development/) | gemini ai, streamlit |
| [Cloud and DevOps](06_cloud_and_devops/) | docker, aws |
| [Data Science and Analytics](07_data_science/) | numpy, pandas |

Each topic keeps its original internal layout. Run examples from their own project directory rather than from the repository root. See [environment and migration instructions](MIGRATION.md).

## Featured data projects

- [customer churn predictor](07_data_science/pandas/project/project_1_customer_churn_predictor.ipynb)
- [food delivery eta predictor](07_data_science/pandas/project/project_2_food_delivery_eta_predictor.ipynb)
- [retail demand forecasting](07_data_science/pandas/project/project_3_retail_demand_forecasting.ipynb)
- [customer segmentation rfm](07_data_science/pandas/project/project_4_customer_segmentation_rfm.ipynb)
- [ab test analysis](07_data_science/pandas/project/project_5_ab_test_analysis.ipynb)
- [finops](07_data_science/pandas/project/project_6_finops/)

## Coverage and evidence

This learning repository contains theory notes, exercises and educational project implementations. Coverage does not imply mastery, independent authorship, production deployment or professional experience. See [detailed coverage](00_overview/topics_covered.ipynb) and the [learning roadmap](00_overview/learning_roadmap.ipynb).

## Topics Covered

- Python Programming
- Data Structures & Collections
- OOP & Advanced Python
- File Handling & Error Handling
- Databases
  - SQLite
  - MongoDB
  - PostgreSQL
- APIs & Backend
  - REST APIs
  - HTTP
  - FastAPI
- Python Environment & Package Management
- Python Development Tools
- Git & GitHub
- AI & Data
  - Gemini API
  - NumPy
  - Pandas (tabular analytics and feature engineering)
  - Applied ML and statistics (NumPy-based educational case studies)
- Streamlit
- Docker & Containerization
- AWS & Cloud

## Practical Projects

- Mad Libs / Interactive Story
- Number Guessing Game
- Movie Ticket Booking using OOP
- YouTube Manager
  - File-based
  - SQLite
  - MongoDB
- REST API CRUD Practice
- API Authentication Practice
- Gemini AI Chatbot
- Streamlit Applications & Dashboards
- Basic FastAPI GET endpoint
- Dockerfile and basic Compose examples
- NumPy Student Performance Analysis
- Six educational data projects listed above, including synthetic AWS-style FinOps analytics

## Verification scope

Local cleanup verification at commit `acd3663`: 71 checks passed, 0 failed, 1 external-service check skipped. All six featured notebooks executed and 16 generated CSV outputs were recreated. A repeat on the primary worktree passed 63 checks with zero failures; dependency installation was skipped on that repeat run. Live MongoDB, Gemini API, AWS and Docker runtime were not tested. AWS service lessons are primarily theory; PostgreSQL and FastAPI are foundational/in progress.

## Goal

Build strong Python fundamentals and practical development skills
for Software Engineering, AI/ML, and Cloud/DevOps.