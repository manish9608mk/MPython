"""Indexes trade storage/write work for query access paths.

A B-tree supports ordered access and equality/range searches. Composite
indexes are sensitive to column order. The planner chooses an access
path based on estimates; an index is not a guarantee of a faster query.
EXPLAIN QUERY PLAN describes SQLite's plan (format can change).
"""
import sqlite3
from contextlib import closing

def main():
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute("CREATE TABLE event(id INTEGER PRIMARY KEY, kind TEXT, stamp INTEGER)")
        db.executemany("INSERT INTO event VALUES (?,?,?)",
                       [(i, "odd" if i%2 else "even", i) for i in range(1000)])
        query = "SELECT id FROM event WHERE kind=? AND stamp>=? ORDER BY stamp,id"
        params = ("odd",995)
        before = db.execute(query,params).fetchall()
        print("Before:",db.execute("EXPLAIN QUERY PLAN "+query,params).fetchall())
        db.execute("CREATE INDEX event_kind_stamp ON event(kind,stamp)")
        db.execute("ANALYZE")
        print("After:",db.execute("EXPLAIN QUERY PLAN "+query,params).fetchall())
        assert db.execute(query,params).fetchall() == before == [(995,),(997,),(999,)]
        # WAL can improve reader/writer overlap in file databases;
        # SQLite still permits only one writer at a time. Do not
        # infer PostgreSQL concurrency behavior from this example.
        print("SQLite indexes: result checks passed")

if __name__ == "__main__":
    main()
