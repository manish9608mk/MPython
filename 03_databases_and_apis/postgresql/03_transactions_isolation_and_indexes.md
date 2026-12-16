# PostgreSQL deeper reference

## Storage and data types

A database contains schemas, which namespace tables, views and other objects. A connection accesses one database. Use qualified identifiers and deliberate search_path settings. Identity columns use sequences; gaps are normal, including after rollback. NUMERIC is exact decimal arithmetic; use it (or integer minor units) for exact monetary values. FLOAT is approximate. timestamptz stores an instant and displays it using the session timezone. JSONB enables structured JSON queries, but do not abandon relational constraints unnecessarily.

## Transactions and concurrency

ACID: atomicity (all or nothing), consistency (valid invariants), isolation (concurrent transactions follow the selected isolation model), durability (committed changes survive failures subject to configured guarantees).
PostgreSQL uses MVCC: statements see row versions according to snapshots. Old versions need vacuuming. Transactions must not remain open needlessly.

| Isolation | PostgreSQL behavior |
|---|---|
| Read uncommitted | Behaves as read committed |
| Read committed | Default; new snapshot per statement |
| Repeatable read | Stable transaction snapshot; concurrent updates may require retry |
| Serializable | Detects anomalies incompatible with serial execution; retry the complete transaction on serialization failure |

SELECT FOR UPDATE locks selected rows against conflicting writes until transaction end. Prefer consistent lock ordering and short transactions. Deadlocks can occur; PostgreSQL aborts one transaction. Retry whole transactions only when safe, not arbitrary statements in an aborted transaction.

## Optional two-session lab

Use a dedicated empty learning database, never production. In session A create a scratch table with an isolated name (confirm it does not already exist), insert one row, commit. Start a transaction and update that row without committing. In session B try updating the same row with SET LOCAL lock_timeout='1s' inside a transaction. Observe the timeout, roll back B, commit A, retry B in a fresh transaction. Remove only the scratch table you created. This is a manual live exercise, not part of the offline verifier.

## Index selection and query planning

B-tree: equality/range/order; GIN: suitable JSONB, arrays and full-text queries depending on operator class; BRIN: useful for large physically correlated tables. Composite index order, selectivity and query predicate matter. Indexes cost writes and disk. A partial index covers matching rows; a unique index enforces uniqueness. EXPLAIN shows estimates; EXPLAIN ANALYZE actually executes the statement, including writes. Use only safe queries or rollback in a scratch environment. Compare estimated/actual rows, loops, scans, sort and buffers. No fixed speedup is guaranteed.

## Migrations

Version schema changes, review SQL, test forward/backward compatibility and backup/recovery. Avoid deploying destructive schema changes at the same moment as incompatible application changes. Alembic is an optional SQLAlchemy migration tool; it is not the same as ORM create_all. Practice it with a disposable database in the application phase.
