# Dependency resolution and reproducibility

The existing venv and pip lessons cover installation and requirements files. This reference explains the difference between expressing requirements and reproducing a resolved environment.

- Direct dependencies: libraries the project explicitly needs.
- Transitive dependencies: dependencies of those libraries.
- Version range: compatible versions the resolver may select.
- Constraints: restrict versions without requesting installation of every constrained package.
- Lockfile: records a resolution and may include platform markers and hashes. Different tools have different lock formats.
- pip freeze: snapshot of installed distributions, not a portable dependency solver or guaranteed cross-platform lock.
- pip check: verifies installed dependency metadata, not behavior, security or compatibility with your application.

## Common workflows

| Tool | Workflow | Suitable for |
| --- | --- | --- |
| pip + venv | python -m venv; python -m pip install -r requirements.txt | Simple isolated projects |
| pip-tools | pip-compile requirements.in; pip-sync requirements.txt | Compiling pinned requirements |
| uv | uv init; uv add; uv lock; uv sync --locked | Integrated environment, resolution and project workflow |
| Poetry | poetry add; poetry lock; poetry install | Project metadata, resolution, lock and environments |
| Conda | conda create; conda activate; environment.yml | Environments containing Python and native libraries |

Commands are examples to run only in a disposable new project, not the repository root. Do not mix dependency managers blindly; select one source of truth for each project. Lockfile semantics vary by tool/version; follow its documentation.

## Environment markers and platform differences

A Python requirement can depend on python_version, sys_platform or architecture. Wheels may be pure Python or platform-specific. A resolution for an Apple Silicon machine does not automatically describe Linux deployment. Test target platforms and Python versions.

## Safety and debugging

Use python -m pip to identify the active interpreter. Inspect python -c "import sys; print(sys.executable)", python -m pip --version, python -m pip list and python -m pip check. Keep secrets and .venv out of version control. Do not run pip-sync in an unrelated environment: it can uninstall packages. Review dependency updates and source indexes, and test after changes. A vulnerability scanner such as pip-audit can detect known advisories but does not prove safety.

## Practice

Use the [local package example](../../packaging/example_project/) to install runtime dependencies and dev extras separately. Build a wheel, install it in a fresh environment and compare the executable with editable mode. Dependency ranges in the example are intentionally not a lockfile. uv, Poetry, pip-tools and auditing tools are explained here but are not automatically installed or tested.

References: https://pip.pypa.io/ ; https://docs.astral.sh/uv/ ; https://python-poetry.org/docs/ ; https://pip-tools.readthedocs.io/
