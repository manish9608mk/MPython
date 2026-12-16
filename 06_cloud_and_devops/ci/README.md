# Container CI/CD reference

The YAML template is inactive because it is outside .github/workflows. It validates Compose configuration and builds a local image without pushing it or deploying. The values are placeholders used only for configuration validation. Review and pin action revisions before enabling any hosted workflow.

For a real AWS release, obtain temporary credentials using an authorized workload identity (such as GitHub OIDC with restricted repository/branch/environment trust). Use separate build and deployment roles, immutable image digests, a reviewed ECR repository, ECS task definition revision, migration job, health checks and rollback plan. Registry push and cloud deployment are deliberately not automated in this repository. See Phase 04 for tests/quality checks.

No hosted CI run, registry push, AWS resource or deployment is verified here.
