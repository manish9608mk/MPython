# FastAPI reference

The existing Docker example remains in Phase 06. This module connects the HTTP concepts from Phase 03 with Pydantic, SQLAlchemy, application configuration, validation, authentication, authorization and testing.

## Request lifecycle

Client -> ASGI server (Uvicorn) -> middleware -> router -> dependency resolution -> validated input -> service -> repository/session -> database -> response validation -> client.

A route defines HTTP semantics; a service coordinates the business operation and transaction; a repository isolates persistence queries. Keep HTTPException at the HTTP boundary where practical. Pydantic validates and serializes data; ORM classes describe persistence. Never return a password hash or secret in a response.

Synchronous def routes are executed in a thread pool by FastAPI. async def routes run on the event loop: use async-compatible I/O and do not block them with synchronous database calls. An async endpoint does not make CPU-bound work faster. BackgroundTasks are suitable for small best-effort work after a response, not a durable queue. Lifespan handles application resources, not per-request transactions.

## Reference project

[Task API](task_api/) is a local educational application with registration, login, owner-scoped CRUD, filtering, pagination, validation, middleware, exception mapping, OpenAPI and automated tests. It uses SQLite by default in its documented local setup and supports an explicitly configured SQLAlchemy database URL. SQLite execution is not proof of PostgreSQL execution.

Authentication identifies a caller. Authorization checks the caller's access to each resource; a valid token alone must not permit another user's data. Use a maintained password-hashing library, verify signed tokens with a fixed algorithm and expected claims, and use HTTPS in a real deployment.

## Production boundary

Real deployment requires secure secret storage, HTTPS, request-size limits, rate limiting, account recovery, token revocation/refresh strategy, monitoring, migrations, backup/recovery and load testing. CORS is a browser rule, not an authorization mechanism. Do not expose this learning API publicly. See https://fastapi.tiangolo.com/ and https://docs.pydantic.dev/ for official references.
