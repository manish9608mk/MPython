# Phase-wise migration and environment setup

This change groups topics by learning phase. The original topic-internal layouts, datasets, databases, Docker build contexts and dependency files are kept together. No application dependencies or business logic are intentionally changed.

## Current repository setup

The phase-wise structure is now available on main.

For an existing clean checkout:

    git pull --ff-only origin main

For a fresh checkout:

    git clone https://github.com/manish9608mk/MPython.git
    cd MPython

Back up local configuration and data before migrating.
Recreate virtual environments instead of moving them.
Never commit credentials or .env files.

## New locations

| Original | New |
| --- | --- |
| `01_basics/` | `01_python_fundamentals/basics/` |
| `02_list/` | `01_python_fundamentals/list/` |
| `03_tuples/` | `01_python_fundamentals/tuples/` |
| `04_sets/` | `01_python_fundamentals/sets/` |
| `05_dictionary/` | `01_python_fundamentals/dictionary/` |
| `06_conditionals/` | `01_python_fundamentals/conditionals/` |
| `07_loop/` | `01_python_fundamentals/loops/` |
| `08_function/` | `02_advanced_python/functions/` |
| `09_oop/` | `02_advanced_python/oop/` |
| `10_decorators/` | `02_advanced_python/decorators/` |
| `11_file_handling/` | `02_advanced_python/file_handling/` |
| `12_error_handling/` | `02_advanced_python/exception_handling/` |
| `13_json/` | `02_advanced_python/json/` |
| `14_db_sqlite3/` | `03_databases_and_apis/sqlite/` |
| `15_api_handling/` | `03_databases_and_apis/rest_api/` |
| `16_mongodb_py/` | `03_databases_and_apis/mongodb/` |
| `24_postgre_sql/` | `03_databases_and_apis/postgresql/` |
| `17_virtual_py/` | `04_development_tools/virtual_environment/` |
| `18_py_related_tools/` | `04_development_tools/python_tools/` |
| `19_git_and_github/` | `04_development_tools/git_and_github/` |
| `20_Gemini_model/` | `05_application_development/gemini_ai/` |
| `21_streamlit/` | `05_application_development/streamlit/` |
| `23_docker/` | `06_cloud_and_devops/docker/` |
| `25_aws/` | `06_cloud_and_devops/aws/` |
| `26_numpy/` | `07_data_science/numpy/` |
| `27_pandas/` | `07_data_science/pandas/` |

## Project-specific environments

Use Python 3.12 and a separate environment per project.

From the relevant dependency-file directory:

    python3.12 -m venv .venv
    ./.venv/bin/python -m pip install -r requirements.txt
    ./.venv/bin/python -m pip check

Use requirements-lock.txt instead wherever that is the
project's recorded dependency file.

For packaging, also install the local project with:

    ./.venv/bin/python -m pip install -e .

The recorded versions were tested on macOS ARM64.
Cross-platform installation is not guaranteed.

Keep NumPy, Pandas and Machine Learning environments separate.
Select the appropriate notebook kernel and preserve relative
dataset paths.

Gemini structured-response tests reuse the chatbot environment.
Docker application dependencies are installed inside images,
not in a host virtual environment.

Use disposable local databases and synthetic learning data.
Keep secrets, virtual environments and generated caches
outside Git.
