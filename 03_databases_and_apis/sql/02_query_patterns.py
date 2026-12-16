"""Executable relational query reference (SQLite, no server).

Each example has a deterministic result. The same core SQL concepts
transfer to PostgreSQL, but dialect details differ. Window functions
require SQLite >= 3.25.0.
"""
import sqlite3
from contextlib import closing

def main():
    with closing(sqlite3.connect(":memory:")) as db:
        db.executescript("""
            PRAGMA foreign_keys = ON;
            CREATE TABLE customer(id INTEGER PRIMARY KEY, name TEXT NOT NULL);
            CREATE TABLE orders(
                id INTEGER PRIMARY KEY, customer_id INTEGER NOT NULL REFERENCES customer(id),
                total_cents INTEGER NOT NULL CHECK(total_cents >= 0)
            );
            INSERT INTO customer VALUES (1,'Asha'),(2,'Ravi'),(3,'Meera');
            INSERT INTO orders VALUES (1,1,100),(2,1,300),(3,2,200);
        """)
        def rows(query, params=()):
            return db.execute(query, params).fetchall()
        assert rows("SELECT name FROM customer WHERE id > ? ORDER BY id", (1,)) == [
            ("Ravi",), ("Meera",)]
        # INNER JOIN excludes unmatched customers; LEFT JOIN keeps them.
        assert rows("SELECT c.name,o.total_cents FROM customer c JOIN orders o ON c.id=o.customer_id ORDER BY o.id") == [
            ("Asha",100),("Asha",300),("Ravi",200)]
        assert rows("""SELECT c.name, COUNT(o.id), COALESCE(SUM(o.total_cents),0)
                       FROM customer c LEFT JOIN orders o ON c.id=o.customer_id
                       GROUP BY c.id,c.name ORDER BY c.id""") == [
            ("Asha",2,400),("Ravi",1,200),("Meera",0,0)]
        assert rows("""SELECT customer_id FROM orders GROUP BY customer_id
                       HAVING SUM(total_cents)>200 ORDER BY customer_id""") == [(1,)]
        assert rows("""SELECT name FROM customer c WHERE NOT EXISTS
                       (SELECT 1 FROM orders o WHERE o.customer_id=c.id)""") == [("Meera",)]
        assert rows("""SELECT id FROM orders WHERE total_cents >
                       (SELECT AVG(total_cents) FROM orders)""") == [(2,)]
        assert rows("""WITH totals AS (SELECT customer_id,SUM(total_cents) AS total
                       FROM orders GROUP BY customer_id)
                       SELECT customer_id,total FROM totals ORDER BY total DESC""") == [(1,400),(2,200)]
        assert rows("""SELECT id, ROW_NUMBER() OVER(PARTITION BY customer_id
                       ORDER BY total_cents DESC,id) FROM orders ORDER BY id""") == [(1,2),(2,1),(3,1)]
        assert rows("""SELECT id,SUM(total_cents) OVER(ORDER BY id
                       ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW)
                       FROM orders ORDER BY id""") == [(1,100),(2,400),(3,600)]
        assert rows("SELECT id FROM customer WHERE id <= 2 UNION SELECT customer_id FROM orders ORDER BY 1") == [(1,),(2,)]
        db.execute("CREATE VIEW customer_totals AS SELECT customer_id,SUM(total_cents) AS total FROM orders GROUP BY customer_id")
        assert rows("SELECT total FROM customer_totals WHERE customer_id=1") == [(400,)]
        assert rows("SELECT NULL = NULL, NULL IS NULL") == [(None,1)]
        # Stable keyset pagination, not an unordered LIMIT.
        assert rows("SELECT id FROM orders WHERE id > ? ORDER BY id LIMIT ?", (1,1)) == [(2,)]
        print("SQL joins, CTEs, windows and views: checks passed")

if __name__ == "__main__":
    main()
