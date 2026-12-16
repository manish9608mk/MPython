"""Versioned schema migration lab (in-memory SQLite only).

Use explicit transactions for schema changes. PRAGMA user_version
is application-defined; here it records the schema revision.
Do not use executescript inside a transaction that you intend to keep,
because its transaction behavior can differ from execute.
"""
import sqlite3
from contextlib import closing

def migrate(db):
    version = db.execute("PRAGMA user_version").fetchone()[0]
    if version not in (0,1,2):
        raise ValueError("Unsupported schema version")
    if version == 0:
        with db:
            db.execute("BEGIN")
            db.execute("CREATE TABLE note(id INTEGER PRIMARY KEY, text TEXT NOT NULL)")
            db.execute("PRAGMA user_version=1")
        version = 1
    if version == 1:
        with db:
            db.execute("BEGIN")
            db.execute("ALTER TABLE note ADD COLUMN archived INTEGER NOT NULL DEFAULT 0 CHECK(archived IN (0,1))")
            db.execute("PRAGMA user_version=2")

def main():
    with closing(sqlite3.connect(":memory:")) as db:
        with db:
            db.execute("CREATE TABLE note(id INTEGER PRIMARY KEY, text TEXT NOT NULL)")
            db.execute("INSERT INTO note VALUES (1,'old data')")
            db.execute("PRAGMA user_version=1")
        migrate(db)
        assert db.execute("SELECT * FROM note").fetchall() == [(1,"old data",0)]
        assert db.execute("PRAGMA user_version").fetchone() == (2,)
        migrate(db)  # no-op on current revision
    with closing(sqlite3.connect(":memory:")) as db:
        migrate(db)
        assert db.execute("PRAGMA user_version").fetchone() == (2,)
    print("Versioned migration checks passed")

if __name__ == "__main__":
    main()
