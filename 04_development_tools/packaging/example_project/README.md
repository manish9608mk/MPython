# Reference package: totals CLI

A complete small development-tool example. The business logic is intentionally simple; the learning target is packaging, test isolation, type checking and reproducibility.

## Setup (from this folder)

Use a dedicated environment outside MPython:

    python3 -m venv /tmp/mpython-phase04-dev
    source /tmp/mpython-phase04-dev/bin/activate
    python -m pip install -e ".[dev]"
    python -m pip check
    python -m pytest
    python -m pytest --cov=mpython_totals --cov-report=term-missing
    python -m ruff check .
    python -m ruff format --check .
    python -m mypy

Ruff is configured to handle imports and formatting; do not run Black and isort on the same files with incompatible configurations. mypy strict checks src, not the test directory in this example. Type checks complement runtime tests.

## Entry points

Create a temporary input outside the repo, for example /tmp/mpython-totals-sample.txt containing:

    food:10
    books:20
    food:5

Run:

    mpython-totals /tmp/mpython-totals-sample.txt
    python -m mpython_totals /tmp/mpython-totals-sample.txt

Both should print {"books": 20, "food": 15}. The CLI returns 1 for read/validation errors and argparse returns 2 for invalid CLI arguments.

## Build and test a wheel

    python -m build --outdir /tmp/mpython-phase04-dist
    python -m venv /tmp/mpython-phase04-wheel
    /tmp/mpython-phase04-wheel/bin/python -m pip install /tmp/mpython-phase04-dist/mpython_reference_totals-0.1.0-py3-none-any.whl
    /tmp/mpython-phase04-wheel/bin/python -m pip check
    /tmp/mpython-phase04-wheel/bin/python -m mpython_totals /tmp/mpython-totals-sample.txt

Build isolation can require network access to install build requirements. No package is uploaded or published.

## Pre-commit

The nested config illustrates local hooks. Do not install these hooks into the MPython root, because their working directory would be the monorepo root. To practice, copy this example into a fresh standalone scratch repository, install the dev extras there, run pre-commit install and pre-commit run --all-files. The configuration checks without auto-editing. Hook environment and CI checks are separate.

See the adjacent [packaging reference](../README.md) for imports/build concepts.
