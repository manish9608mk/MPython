# Phase 03 — Databases and APIs

[Back to repository](../README.md) · [Database learning map](../00_overview/05_databases.ipynb) · [API learning map](../00_overview/06_apis_backend.ipynb)

A gap-first Python reference library. Existing SQLite, MongoDB and REST projects remain available; new lessons deepen the missing relational, database-driver and API reliability concepts. Repository coverage is separate from personal mastery.

## Topic index

| Area | Existing material | New reference or lab |
| --- | --- | --- |
| SQL design | SQLite/PostgreSQL foundations | [Keys, normalization, NULL and evaluation order](sql/01_relational_design.md) |
| SQL querying | CRUD | [Joins, grouping, subqueries, CTE, windows, views, pagination](sql/02_query_patterns.py) |
| SQLite | [Original theory and YouTube projects](sqlite/) | [Constraints/transactions](sqlite/theory/02_constraints_and_transactions.py), [indexes/plans](sqlite/theory/03_indexes_and_query_plans.py), [versioned migrations](sqlite/theory/04_schema_migrations.py) |
| PostgreSQL | [Original introductory notes](postgresql/01_postgresql_basics.py) | [Complete lab index and setup](postgresql/README.md), [SQL lab](postgresql/02_schema_and_queries.sql), [MVCC/isolation/indexes](postgresql/03_transactions_isolation_and_indexes.md), [additional joins/CTEs/views](postgresql/06_joins_ctes_views.sql) |
| Python PostgreSQL | New driver labs | [Psycopg](postgresql/04_psycopg_connection.py), [connection pool](postgresql/05_connection_pool.py) |
| ORM | New | [SQLAlchemy reference](sqlalchemy/README.md), [models and sessions](sqlalchemy/01_models_and_sessions.py) |
| MongoDB | [Existing CRUD, indexing, basic aggregation](mongodb/) | [Data modeling and advanced concepts](mongodb/theory/02_modeling_and_aggregation.md), [optional live lab](mongodb/project/02_queries_indexes_aggregation.py) |
| REST APIs | [Existing requests examples](rest_api/) | [Contracts and reliability](rest_api/theory/03_contracts_and_reliability.md), [actual local HTTP client](rest_api/project/02_local_http_client.py), [idempotency and rate-limit models](rest_api/project/03_idempotency_and_rate_limit.py) |

## Manual execution

Use separate virtual environments for MongoDB, REST API,
PostgreSQL and SQLAlchemy. Install their requirements-lock.txt.

SQLite examples use Python's built-in sqlite3.

MongoDB projects accept MPYTHON_MONGO_URI and MPYTHON_MONGO_DB
for disposable local databases. Existing Atlas configuration
is supported when a local URI is not configured.

REST lessons use JSONPlaceholder sample-user data when
FreeAPI has a connection failure or timeout.
TLS errors are not silently ignored. JSONPlaceholder writes
are simulated; never send real authentication tokens to it.

Local MongoDB CRUD, indexing and aggregation, PostgreSQL
queries and connection pooling, SQLAlchemy sessions and
REST fallback checks have passed.

Atlas and FreeAPI live connectivity remain unverified.

See [PostgreSQL](postgresql/README.md) and
[SQLAlchemy](sqlalchemy/README.md) for project instructions.

## Reference boundaries

- Parameterize values; allowlist or safely quote identifiers separately.
- SQLite and PostgreSQL share core SQL but differ in types, concurrency and dialect.
- An ORM does not replace understanding SQL, query plans and transactions.
- Local in-memory idempotency/rate-limit examples are models, not production distributed implementations.
- Full Alembic practice, FastAPI routing, authentication implementation and production backend integration remain for the application development phase.
- Existing example data and database files were preserved. Legacy interactive projects and all theory notes have not received an exhaustive line-by-line audit.
