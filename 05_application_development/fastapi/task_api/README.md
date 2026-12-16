# Task API — educational backend

## Layout

app/models.py: persistence; schemas.py: validation and response contracts; repository.py: queries; service.py: writes and transaction handling; security.py: password hashes and JWT; main.py: factory, dependencies, routing and HTTP mapping. tests/: in-process HTTP integration. migrations/: versioned database schema.

## Local use

Install Phase 05 dependencies in a dedicated environment as described in ../../README.md. Run from this directory. Choose a **new disposable** directory, never point the migration at your existing databases.

    LAB_DIR=$(mktemp -d)
    export MPYTHON_DATABASE_URL="sqlite:///$LAB_DIR/tasks.db"
    export MPYTHON_SIGNING_SECRET="$(python -c 'import secrets; print(secrets.token_hex(32))')"
    python -m alembic upgrade head
    python -m uvicorn app.main:from_env --factory --host 127.0.0.1 --port 8000

Open http://127.0.0.1:8000/docs for the local OpenAPI UI. Register a synthetic username and unique demo password, log in, then use the returned access token in the Authorize dialog. Login accepts JSON (this is not an OAuth authorization server). Stop with Ctrl-C; remove the exported secret from the shell using unset MPYTHON_SIGNING_SECRET. Do not publish tokens or passwords.

| Method | Path | Purpose |
| --- | --- | --- |
| GET | /health | Liveness |
| POST | /api/v1/users | Register |
| POST | /api/v1/login | Issue short-lived bearer token |
| GET | /api/v1/tasks | Owner-scoped list, after/limit/done |
| POST | /api/v1/tasks | Create |
| GET/PUT/DELETE | /api/v1/tasks/{task_id} | Read/replace/remove owned item |

Run python -m pytest -q tests from this directory. Tests use temporary SQLite files. For schema migration practice run python -m alembic current; generate future revisions only in a scratch copy and review their SQL. The initial downgrade deletes the learning tables and is not a recovery strategy. The verifier exercises upgrades/downgrades on a disposable database only.

PostgreSQL can be configured with a postgresql+psycopg SQLAlchemy URL and restricted scratch account after installing the Phase 03 driver. Live PostgreSQL compatibility must be tested separately. The app intentionally does not create schema at normal startup; migrations are explicit. The initialize flag is for fresh test databases only.

Scope: no refresh tokens, revocation, email, real identity provider, public deployment, distributed rate limiter or durable background jobs. Use the Phase 03 reliability and database references for those concepts. Never deploy this demo as-is.
