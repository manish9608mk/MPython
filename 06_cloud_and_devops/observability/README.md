# Observability and release operations

Logs describe events; metrics aggregate numeric signals; traces connect work across components using trace/span context. Correlate request IDs where useful, but never use IDs as unbounded metric labels. Use structured logging, bounded retention and redaction. Sampling reduces trace volume but can hide rare events.

Monitor request rate, errors, latency and saturation. Define SLIs and SLOs; an error budget is the allowed failure fraction over a window. Alert on sustained user impact rather than individual requests; use actionable runbooks. Liveness indicates process health; readiness indicates ability to serve traffic. Do not declare a deployment healthy merely because a container started.

Prometheus collects metrics via supported exporters/scrapes; Grafana visualizes data; OpenTelemetry provides instrumentation and export standards. CloudWatch is an AWS operational service. This reference demonstrates concepts, not installed monitoring infrastructure. See the [synthetic metrics lab](01_metrics_and_alerts.py) and Phase 04 structured logging.

CI/CD sequence: lint/test -> build immutable artifact -> scan -> publish reviewed image -> migrate database separately -> deploy -> verify readiness and metrics -> rollback if necessary. Rollbacks must account for schema compatibility. Use separate environments, explicit approvals and least-privilege short-lived identity. Never publish or deploy solely because a template exists.
