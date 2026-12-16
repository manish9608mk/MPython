# Phase-wise migration and environment setup

This change groups topics by learning phase. The original topic-internal layouts, datasets, databases, Docker build contexts and dependency files are kept together. No application dependencies or business logic are intentionally changed.

## Safest local migration

Keep your old checkout and any local data, uncommitted changes, virtual environments and .env files intact. On an existing clone, run:

```bash
git fetch origin
git worktree add -b phase-wise-local ../MPython-phase-wise origin/phase-wise-restructure
cd ../MPython-phase-wise
```

Alternatively, after the changes have been merged, use a fresh clone of main. Do not copy an old virtual environment into a moved project: its executables can contain absolute paths. Before leaving an old environment, activate it and save its dependencies with `python -m pip freeze > /path/to/local-backup-requirements.txt` (use a private local path). Never commit .env or secrets. Copy only necessary local config files manually to the corresponding new project, never post their values.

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

## Create a fresh environment (macOS/Linux)

For an individual project, change into the project directory that contains its requirements.txt. Run:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

If no requirements file exists, install the dependencies documented for that project, or use your saved dependency list. For Gemini, use `05_application_development/gemini_ai/01_chatbot_using_gemini/`; for Streamlit, use `05_application_development/streamlit/`. Run the original entry point from the relevant project directory. Re-select the new interpreter in your IDE.

For NumPy/Pandas notebooks, create a fresh environment in `07_data_science/` and install the libraries required by the notebooks (at minimum numpy, pandas, matplotlib and jupyter for the Pandas projects, with openpyxl/pyarrow or scikit-learn where needed). Activate it and launch Jupyter from the notebook's original working directory within the moved topic. Projects 1–5 share relative data/ and figures/ folders; FinOps has its own data/ and outputs/. Select the new kernel. Do not commit generated virtual environments, keys, or local secrets.

## Verification before merging

- Check the new folder paths in IDE run configurations, notebook kernels and any local scripts that refer to the old paths.
- Run basic Python examples from their own folder; verify any relative file paths.
- Run notebooks from their project folder and confirm data loads and outputs are written to the intended location.
- Run database demos against disposable/local test databases, not production databases.
- Run the Gemini and Streamlit apps using private local credentials and the required environment.
- Build Docker examples from their own Dockerfile directories; check Docker Compose from its existing directory.
- Review any remaining old absolute or root-relative paths before merging. The repository restructure is not a substitute for running the programs on your machine.
