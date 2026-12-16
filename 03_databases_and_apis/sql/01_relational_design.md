# Relational design — reference

A relation is logically a set of tuples; SQL query results may contain duplicates unless DISTINCT is used. A primary key identifies each row. A foreign key references a candidate key in another (or the same) table.

Example: customers (id, email), products (id, name), orders (id, customer_id), order_items (order_id, product_id, quantity, unit_price_cents). The last table resolves the many-to-many relationship between orders and products. Store the price at purchase time, not just the current product price.

## Constraints and normalization

- PRIMARY KEY: unique row identifier, not null (SQLite has historical exceptions for some primary-key declarations).
- FOREIGN KEY: referential integrity; decide RESTRICT, CASCADE or SET NULL deliberately.
- UNIQUE: candidate-key rule; treatment of NULL depends on engine/options.
- NOT NULL: required value. CHECK: expression must not be false; NULL can pass, so add NOT NULL when required.
- DEFAULT: supplies a value when omitted, not necessarily when explicitly NULL.

1NF: atomic values for the chosen relational domain, no repeating column groups. 2NF: no non-key attribute dependent on only part of a candidate key. 3NF: for each nontrivial dependency X -> A, X is a superkey or A is prime. BCNF requires every nontrivial determinant to be a superkey.

Example: order_items(order_id, product_id, product_name, quantity) with key (order_id, product_id) has a partial dependency product_id -> product_name. Move product_name to products. A customer address should not be inferred from an order's historical shipping address.

Normalization reduces update anomalies; denormalization is a measured trade-off, not a default.

## NULL and SQL logic

NULL represents unknown or absent information. Use IS NULL, not = NULL. Comparisons with NULL typically return UNKNOWN; WHERE keeps TRUE only. COUNT(*) counts rows, COUNT(column) counts non-NULL values. NOT IN can become UNKNOWN if its list contains NULL; use NOT EXISTS with explicit matching semantics.

## Query evaluation model

FROM/JOIN -> WHERE -> GROUP BY -> HAVING -> SELECT -> DISTINCT -> ORDER BY -> LIMIT. This is a conceptual order, not a physical execution plan. Window functions preserve row cardinality unlike GROUP BY. An ORDER BY with unique tie-breaker is needed for deterministic pagination.

See [query lab](02_query_patterns.py) and [constraints lab](../sqlite/theory/02_constraints_and_transactions.py).
