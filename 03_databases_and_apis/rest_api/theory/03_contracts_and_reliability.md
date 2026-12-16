# REST API design and reliable clients

The original lessons cover HTTP methods, headers, status codes, JSON and authentication. This reference focuses on the behavior that matters when composing real applications.

## Resource contracts

Use nouns for resources: /orders, /orders/{id}. A path parameter identifies a resource; query parameters filter, sort or paginate a collection. The contract specifies accepted types, constraints, response schema, status codes and error format. OpenAPI is a machine-readable contract, not proof that implementation conforms.

| Method | Safe (read-only intent) | Idempotent semantics |
| --- | --- | --- |
| GET, HEAD | Yes | Yes |
| PUT, DELETE | No | Yes |
| POST, PATCH | No | Not guaranteed |

Idempotence means repeated identical requests have the same intended server-side effect, not that every response/status must be identical. PUT usually supplies a full replacement representation; PATCH describes a partial change. POST may create a resource and return 201 with Location. A successful DELETE can return 204 without a body. Repeating it might return 404. Do not parse empty bodies as JSON.

## Errors and validation

400: malformed/invalid request; 401: missing or invalid authentication; 403: forbidden; 404: resource not found; 409: conflict; 422: semantically invalid content (where the contract uses it); 429: throttled; 5xx: server-side failure. Use a stable error shape containing a machine-readable code, a useful message and optionally field errors/request ID. Do not expose credentials, private records or stack traces.

## Authentication and authorization

Authentication identifies the caller; authorization decides whether the caller can perform an operation on the specific resource. Validate permissions server-side on every relevant request. Bearer tokens require HTTPS outside localhost; never place them in URLs/logs. A JWT is a token format, not automatic authentication. Validate signature, expiry, issuer, audience and permitted algorithms; do not trust decoded claims alone. OAuth is an authorization framework, OpenID Connect adds an identity layer. CORS is browser policy, not authentication or an authorization boundary.

## Reliability

- Set explicit connect/read timeouts when the HTTP library supports both. A per-operation timeout is not necessarily an overall request deadline.
- Retry transient network errors and selected 429/5xx responses only when the operation is safe to retry. Use bounded exponential backoff, jitter, and respect Retry-After. A timed-out request may already have succeeded.
- POST retry needs server-supported idempotency (a durable unique key, request fingerprint and stored response with transactional handling). A client-generated key alone does not make an operation idempotent.
- Pagination: offset/limit is simple but concurrent changes can shift rows; cursor/keyset works with a stable ordering and unique tie-breaker. Keep cursor opaque in public APIs, validate it, and enforce page bounds.
- Rate limiting protects resources; distinguish burst limits, sustained limits and per-user/global quotas. In-memory counters do not coordinate multiple worker processes.
- Version contracts intentionally; prefer backward-compatible changes, document deprecations.
- TLS, input validation, authorization, bounded response sizes, structured logging and secret handling are independent controls.

[Local HTTP client](../project/02_local_http_client.py) exercises actual loopback HTTP requests. [Idempotency and rate-limit model](../project/03_idempotency_and_rate_limit.py) illustrates server-side semantics in a single process, not production middleware.
