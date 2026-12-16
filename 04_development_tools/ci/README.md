# CI workflow reference

[python-checks.example.yml](python-checks.example.yml) is a sample GitHub Actions configuration. It intentionally resides outside .github/workflows so it cannot start jobs or consume CI resources by itself. No secret is required.

A workflow has events, jobs, runners, steps, permissions and optionally a matrix. The example runs on pull requests or explicit dispatch, uses read-only repository permissions, installs the example package and dev dependencies, runs lint, formatter check, static checking, tests with coverage, and builds distributions.

For a real repository, verify supported runner/action versions and pin actions to reviewed commit SHAs where practical. Use minimal token permissions. Do not expose privileged secrets to untrusted code. Keep caches/artifacts separate from credentials. Tests should fail the job on a nonzero exit code.

Local commands and CI are complementary: a passing local run is not evidence that a hosted workflow ran. Enable an adapted workflow only after reviewing its cost, trigger, path and security settings. Deployment and cloud-specific automation belong to Phase 06.
