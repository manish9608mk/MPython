# Local FastAPI + PostgreSQL Compose integration

This reuses Phase 05's Task API and Alembic migration rather than copying business logic. Build context is the repository root; Dockerfile-specific ignore rules restrict the files sent to the builder. The first stage installs dependencies into a virtual environment; the second contains the runtime. The application runs as a non-root UID, drops capabilities, uses a read-only filesystem with temporary storage and caps its CPU/memory. PostgreSQL is accessible by service name on the Compose network, not exposed to the host.

## Optional local run

Requires Docker Desktop/Engine with Compose v2 and enough local resources. Image downloads and builds may use the internet. Use a new disposable project name and unique passwords. Do not use an existing database or expose the app publicly.

From this directory:

    export MPYTHON_DB_PASSWORD="$(python3 -c 'import secrets; print(secrets.token_hex(24))')"
    export MPYTHON_SIGNING_SECRET="$(python3 -c 'import secrets; print(secrets.token_hex(32))')"
    export COMPOSE_PROJECT_NAME=mpython-task-lab
    docker compose config --quiet
    docker compose up --build -d --wait
    curl --fail http://127.0.0.1:18080/health
    docker compose ps
    docker compose logs --tail=50 api

Use an unused project name and port if either is already occupied. Compose waits for the database health check before starting the API; the migration then runs before Uvicorn. The health endpoint demonstrates liveness, not a database readiness probe. Try synthetic accounts/tasks in /docs to verify persistence. Never paste tokens into tracked files.

Stop using docker compose down. This preserves the named data volume. Only when you explicitly want to discard this disposable project's data, run docker compose down -v after verifying the project name. Keep the database password for as long as that volume exists; changing the environment variable does not change an already initialized PostgreSQL user's password. Unset the exported secrets when finished.

## Design notes

- EXPOSE documents a port; ports publishes it. Binding 127.0.0.1 limits access to the host on modern Docker releases.
- Named volumes persist independently of container replacement. Bind mounts use host paths and permissions.
- A restart policy is not health-based recovery. Health checks are signals; Compose startup ordering does not handle every subsequent outage.
- Layer caching works best when stable dependency inputs precede application code. Multi-stage builds omit the build-stage filesystem but do not guarantee a small or secure image.
- Registry tags are mutable references; digests identify immutable content. Review provenance, scan images and rebuild when dependencies change. Pin a reviewed digest for reproducible releases; these learning images intentionally use version tags.
- Never pass credentials as Docker build arguments or bake them into layers. Environment-based secrets here are a local convenience, not a production secret store.
- Single-instance migration is appropriate for this demo, not concurrent rolling deployments. A real deployment uses separate migrations, readiness, HTTPS, robust secret delivery, backups and monitoring.

Local integration verification passed: health checks,
registration, JWT login, unauthorized-access rejection,
task CRUD and database persistence after container recreation.
The rebuilt image matched all 27 recorded Python dependencies.

A Compose config check alone does not prove runtime behavior.

Official references: https://docs.docker.com/build/building/multi-stage/ and https://docs.docker.com/compose/how-tos/startup-order/
