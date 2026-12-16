# Testing and quality checks

Use the [packaging example](../packaging/example_project/) as the practical reference rather than creating a duplicate project. Its tests demonstrate normal and boundary input, error paths, fixtures, parameterized cases, temporary paths, captured output/logs and a mocked filesystem failure.

## Testing levels

Unit tests: small behavior without external dependencies. Integration tests: collaboration across boundaries such as a real temporary file or database. End-to-end tests: entire user workflow from entry point to output. The CLI tests in this repository are local integration tests; they do not establish deployment correctness.

Arrange -> Act -> Assert. Test public contracts, not arbitrary implementation details. Do not mock everything; use real temporary files when practical. Patch the name used by the code under test. A fixture supplies reusable setup and may use yield for teardown. Parameterize to exercise equivalent classes of cases without copy/paste.

Coverage measures which statements/branches executed, not whether the assertions were meaningful. Inspect uncovered branches and test failure behavior. pytest discovers tests named test_*.py by convention. Run python -m pytest -q, or python -m pytest -k invalid for selected tests.

## Quality layers

Ruff: lint rules and formatting. Black: formatter. isort: import organization. mypy: static type checker. pytest: runtime behavior. pre-commit: local hook orchestration. CI: independent checks on a shared change. None replaces the others.

Use the sample pyproject.toml for coherent configuration. Annotations are not runtime validation. Avoid broad ignore rules; fix issues or document narrow exceptions. The existing Phase 02 profiling lesson covers measurement; debugging is for correctness, profiling is for performance.

References: https://docs.pytest.org/ ; https://docs.astral.sh/ruff/ ; https://mypy.readthedocs.io/ ; https://pre-commit.com/
