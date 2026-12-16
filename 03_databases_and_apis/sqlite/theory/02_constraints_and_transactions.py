"""SQLite deeper reference: integrity, atomicity and savepoints.

SQLite foreign-key checks must be enabled per connection. Parameter
binding separates data from SQL syntax. A connection context manager
commits or rolls back a transaction; it does not close the connection.
Use closing() as well when the connection lifetime ends.
"""
import sqlite3
from contextlib import closing

def main():
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute("PRAGMA foreign_keys = ON")
        db.executescript("""
            CREATE TABLE account(id INTEGER PRIMARY KEY,
                name TEXT UNIQUE NOT NULL,
                balance INTEGER NOT NULL CHECK(balance>=0));
            INSERT INTO account VALUES (1,'Asha',100),(2,'Ravi',50);
        """)
        def balances():
            return db.execute("SELECT balance FROM account ORDER BY id").fetchall()
        try:
            with db:
                db.execute("UPDATE account SET balance=balance-? WHERE id=?", (200,1))
                db.execute("UPDATE account SET balance=balance+? WHERE id=?", (200,2))
        except sqlite3.IntegrityError:
            pass
        else:
            raise AssertionError("negative balance accepted")
        assert balances() == [(100,),(50,)]
        with db:
            db.execute("UPDATE account SET balance=balance-? WHERE id=?", (30,1))
            db.execute("UPDATE account SET balance=balance+? WHERE id=?", (30,2))
        assert balances() == [(70,),(80,)]
        with db:
            db.execute("BEGIN")
            db.execute("SAVEPOINT partial")
            db.execute("UPDATE account SET balance=0 WHERE id=1")
            db.execute("ROLLBACK TO partial")
            db.execute("RELEASE partial")
        assert balances() == [(70,),(80,)]
        db.execute("CREATE TABLE movement(id INTEGER PRIMARY KEY, account_id INTEGER NOT NULL REFERENCES account(id))")
        try:
            with db:
                db.execute("INSERT INTO movement VALUES (?,?)", (1,999))
        except sqlite3.IntegrityError:
            pass
        else:
            raise AssertionError("orphan accepted")
        assert db.execute("SELECT count(*) FROM movement").fetchone() == (0,)
        name = "O'Neil"
        with db:
            db.execute("INSERT INTO account(name,balance) VALUES (?,?)",(name,0))
        assert db.execute("SELECT balance FROM account WHERE name=?", (name,)).fetchone() == (0,)
        print("SQLite constraints and transactions: checks passed")

if __name__ == "__main__":
    main()
