# SQLAlchemy and migration reference

[Runnable ORM example](01_models_and_sessions.py) uses SQLAlchemy 2.x with SQLite. It covers declarative models, relationships, unit of work, flush, commit, rollback and selectinload. It does not prove PostgreSQL driver integration.

Engine -> connection pool -> connection -> transaction. Session -> identity map + pending changes -> flush -> commit/rollback. Scope sessions to a unit of work. Do not use one global Session across concurrent requests. SQLAlchemy Core uses tables/expressions; ORM maps classes to rows. Inspect generated SQL when performance matters.

For PostgreSQL, use a SQLAlchemy URL with the postgresql+psycopg dialect and the learning database credentials supplied outside the code. A libpq DSN is not necessarily a SQLAlchemy URL. Use URL.create for separate connection fields; it avoids manual password quoting. Pool settings depend on server limits and worker counts.

## Migrations

Alembic maintains revision scripts and a database revision table. A usual workflow in a fresh sandbox: initialize migrations, configure the connection securely, create/review a revision, upgrade, verify the schema, and test a downgrade only if supported by the migration. Autogeneration is a starting point, not a guarantee; manually review renames, types, constraints and data changes. create_all does not migrate existing tables. A full Alembic lab is deferred to application integration.

Reference: https://docs.sqlalchemy.org/en/20/ and https://alembic.sqlalchemy.org/
