# Python packages and packaging

A module is an importable unit, usually a .py file. A package groups modules and may contain subpackages. A regular package has __init__.py; namespace packages can span multiple directories without one. A distribution is the installable artifact; its name need not match the import name.

## Import behavior

Python checks sys.modules (the module cache), then import finders/loaders. Top-level code executes when a module is first loaded in a process, not at every ordinary import. Avoid import-time I/O and side effects. Circular imports can see partially initialized modules. Resolve by moving shared interfaces or reorganizing dependencies.

Absolute imports identify the package from its root. Relative imports use dots and require package context. Running a package module with python -m package.module differs from executing its .py path: the latter can lose package context. __name__ == "__main__" is the entry-point guard.

## Modern project

The [example project](example_project/) uses a src layout, setuptools build backend, pyproject.toml, typed business logic, command line entry point and tests. The src layout prevents accidentally importing an uninstalled package from the project root. An editable install links source changes into the environment, but metadata or build changes may require reinstalling.

- Build system: tools and backend used to build a distribution.
- Project metadata: name, version, supported Python versions, runtime dependencies.
- Optional dependency groups: extras selected at installation.
- Wheel: built distribution, normally installed without executing a source build.
- Source distribution: source archive and metadata from which a wheel can be built.
- Build isolation: temporary environment for build dependencies; distinct from application dependencies.
- A lockfile or fully pinned environment is a reproducibility tool, not a substitute for package metadata.

Do not publish this example to PyPI. Build locally and inspect/install its wheel in a disposable environment. Version numbers are illustrative, not release claims.

Reference: https://packaging.python.org/ and https://docs.python.org/3/reference/import.html
