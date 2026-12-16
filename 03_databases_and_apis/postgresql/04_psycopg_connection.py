"""Psycopg 3: connections, parameters, transactions and rollback.

Requires psycopg[binary] and an explicitly supplied MPYTHON_PG_DSN
for a disposable local learning database. No default credentials.
The driver uses %s for values regardless of their Python type.
Never interpolate user-supplied values into SQL. Identifiers require
psycopg.sql.Identifier or a fixed allowlist, not value placeholders.
A connection context commits on success, rolls back on error and closes.
"""
import os
from decimal import Decimal

def main():
    import psycopg
    dsn = os.environ.get("MPYTHON_PG_DSN")
    if not dsn:
        raise SystemExit("Set MPYTHON_PG_DSN for a disposable learning database")
    with psycopg.connect(dsn, connect_timeout=5) as db:
        with db.cursor() as cursor:
            cursor.execute("CREATE TEMP TABLE mp_item(id integer PRIMARY KEY, name text NOT NULL, price numeric NOT NULL CHECK(price>=0))")
            cursor.execute("INSERT INTO mp_item VALUES (%s,%s,%s)", (1,"O'Neil",Decimal("12.50")))
            assert cursor.execute("SELECT price FROM mp_item WHERE id=%s", (1,)).fetchone() == (Decimal("12.50"),)
            # Nested transaction makes a savepoint when a transaction is active.
            try:
                with db.transaction():
                    cursor.execute("INSERT INTO mp_item VALUES (%s,%s,%s)", (2,"bad",Decimal("-1")))
            except psycopg.errors.CheckViolation:
                pass
            else:
                raise AssertionError("negative price accepted")
            assert cursor.execute("SELECT count(*) FROM mp_item").fetchone() == (1,)
    print("Psycopg live temporary-table checks passed")

if __name__ == "__main__":
    main()
