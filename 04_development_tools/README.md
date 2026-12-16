# Phase 04 — Development Tools

[Back to repository](../README.md) · [Environment learning map](../00_overview/07_python_environment_package_management.ipynb) · [Development tools map](../00_overview/08_python_development_tools.ipynb) · [Git learning map](../00_overview/09_git_github.ipynb)

A gap-first reference library. Existing Python ecosystem, venv, pip and Git notes are retained; the new examples demonstrate a reproducible professional Python development workflow. File availability does not imply personal mastery.

## Topic index

| Area | Existing reference | New depth / practice |
| --- | --- | --- |
| Environments | [venv, pip, requirements](virtual_environment/) | [Resolution, constraints, locking, uv, Poetry, pip-tools](virtual_environment/theory/05_dependency_resolution_and_locking.md) |
| Python tools | [Ecosystem overview](python_tools/intro.py) | [Logging and configuration](python_tools/02_logging_and_configuration.py), [debugging](python_tools/03_debugging_reference.md) |
| Modules/packages | Earlier examples | [Import system, relative imports, distributions, wheels](packaging/README.md) |
| Modern packaging | New | [Typed package with pyproject.toml, src layout, CLI, extras](packaging/example_project/) |
| Testing | Phase 01/02 assertions and unit tests | [Testing reference](testing/README.md), [pytest unit and integration tests](packaging/example_project/tests/) |
| Code quality | New | Ruff lint/format, mypy strict, coverage and pre-commit example in the package |
| Git | [Existing commands and theory](git_and_github/) | [Isolated Git lab](git_and_github/03_isolated_git_lab.py), [recovery and workflows](git_and_github/04_recovery_and_workflows.md), [conflict/cherry-pick/reflog lab](git_and_github/05_conflict_and_recovery_lab.py) |
| GitHub Actions | Existing conceptual notes | [CI reference](ci/README.md), [inactive workflow template](ci/python-checks.example.yml) |

## Verify

From this directory, Python 3.10+ and Git 2.28+:

    python3 verify_new_lessons.py

Default checks use only standard library and Git; all working files and the test Git repository are temporary. The optional full development-tool verification requires installing dev extras in an isolated environment:

    python3 -m venv /tmp/mpython-phase04-dev
    source /tmp/mpython-phase04-dev/bin/activate
    python -m pip install -e "./packaging/example_project[dev]"
    python -m pip check
    python verify_new_lessons.py --dev

The runner checks pytest with coverage, lint, format, mypy and a wheel/sdist build in a temporary output directory. The build may download build dependencies. It does not publish a package, push to a remote, install Git hooks into MPython or enable CI. See the [example README](packaging/example_project/README.md) for wheel installation and optional pre-commit practice.

## Scope

The examples are local educational tooling, not a claim of production release or hosted CI execution. uv, Poetry, pip-tools, Black, isort, pre-commit hooks and GitHub settings are reference topics; only explicitly executed checks count as verified. Existing legacy notes have not been exhaustively audited line by line. Use the same toolchain consistently within each project.
