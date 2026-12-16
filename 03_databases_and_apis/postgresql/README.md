# PostgreSQL reference and labs

- [Original foundations](01_postgresql_basics.py)
- [Executable SQL: constraints, CRUD, joins, CTE, window functions, JSONB, index and rollback](02_schema_and_queries.sql)
- [Types, MVCC, locks, isolation, indexes and migrations](03_transactions_isolation_and_indexes.md)
- [Psycopg connection and transaction](04_psycopg_connection.py)
- [Connection pool](05_connection_pool.py)
- [RIGHT/FULL joins, recursive CTE and temporary view](06_joins_ctes_views.sql)

## Local live lab (optional)

Use a disposable PostgreSQL database and a non-superuser account authorized for that database. Do not point these exercises at production, a shared database, or existing application data. Do not commit passwords or DSNs. The introductory Docker example binds to localhost and obtains its password from the environment. Use a unique local password and do not expose the database publicly.

Install the optional dependencies in a dedicated virtual environment using the instructions in [Phase 03 README](../README.md).

Set MPYTHON_PG_DSN securely in your shell/session or using your local secret-management workflow. A DSN may omit a password when your own local authentication configuration supports it. PostgreSQL libpq also supports .pgpass with restrictive permissions. Do not paste an actual secret into GitHub or chat.

For psql, prefer a DSN without embedded passwords and use a secure password prompt or .pgpass so secrets do not appear in process arguments. From this directory:

    psql -X -v ON_ERROR_STOP=1 "$MPYTHON_PG_DSN" -f 02_schema_and_queries.sql
    psql -X -v ON_ERROR_STOP=1 "$MPYTHON_PG_DSN" -f 06_joins_ctes_views.sql
    python3 04_psycopg_connection.py
    python3 05_connection_pool.py

The SQL script creates temporary tables inside a transaction and rolls back. Psycopg creates a temporary table scoped to its connection. The pool example runs SELECT only. These labs require a real PostgreSQL service; SQLite tests cannot establish PostgreSQL correctness.

Reference: https://www.postgresql.org/docs/current/ and https://www.psycopg.org/psycopg3/docs/
