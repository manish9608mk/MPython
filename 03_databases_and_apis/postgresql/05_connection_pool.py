"""Connection pooling with psycopg_pool (optional live lab).

A pool reuses connections and bounds concurrent database sessions.
Borrow briefly, release promptly, never share a borrowed cursor across
unrelated tasks. Pool size is a resource limit, not a speed target.
Use one application-managed pool rather than constructing one per query.
"""
import os

def main():
    from psycopg_pool import ConnectionPool
    dsn = os.environ.get("MPYTHON_PG_DSN")
    if not dsn:
        raise SystemExit("Set MPYTHON_PG_DSN for a disposable learning database")
    with ConnectionPool(dsn, min_size=1, max_size=2, timeout=5,
                        kwargs={"connect_timeout":5}, open=False) as pool:
        pool.wait(timeout=10)
        with pool.connection() as db:
            assert db.execute("SELECT %s::int + %s::int",(2,3)).fetchone() == (5,)
        with pool.connection() as db:
            assert db.execute("SELECT 1").fetchone() == (1,)
    print("Psycopg pool live checks passed")

if __name__ == "__main__":
    main()
