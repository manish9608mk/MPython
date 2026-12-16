-- Optional PostgreSQL lab: temporary objects, no durable schema changes.
BEGIN;
CREATE TEMP TABLE mp_left(id integer PRIMARY KEY);
CREATE TEMP TABLE mp_right(id integer PRIMARY KEY);
INSERT INTO mp_left VALUES (1),(2);
INSERT INTO mp_right VALUES (2),(3);
SELECT l.id AS left_id,r.id AS right_id FROM mp_left l
RIGHT JOIN mp_right r ON l.id=r.id ORDER BY r.id;
SELECT l.id AS left_id,r.id AS right_id FROM mp_left l
FULL JOIN mp_right r ON l.id=r.id ORDER BY COALESCE(l.id,r.id);
CREATE TEMP VIEW mp_matches AS SELECT l.id FROM mp_left l JOIN mp_right r USING(id);
SELECT * FROM mp_matches;
-- Recursive CTE: anchor, recursive term, termination condition.
WITH RECURSIVE numbers(n) AS (
    VALUES (1)
    UNION ALL
    SELECT n+1 FROM numbers WHERE n<5
)
SELECT sum(n) FROM numbers;
DO $$
BEGIN
    IF (SELECT count(*) FROM mp_matches) <> 1 THEN
        RAISE EXCEPTION 'unexpected view result';
    END IF;
    IF (SELECT count(*) FROM mp_left l FULL JOIN mp_right r ON l.id=r.id) <> 3 THEN
        RAISE EXCEPTION 'unexpected full join result';
    END IF;
END $$;
ROLLBACK;
