"""Iteration: iterable vs iterator, and useful built-ins.

An iterable can provide an iterator via iter().
An iterator returns successive values with next(), then raises StopIteration.
A for loop handles that protocol automatically.
range is a compact sequence; zip, map and filter are lazy iterators.
Use for to traverse an iterable even when its length is unknown.
Use while when repetition depends on a condition.
"""

items = [10, 20, 30]
it = iter(items)
assert next(it) == 10
assert next(it) == 20
assert next(it) == 30
assert next(it, None) is None
assert list(it) == []  # exhausted
assert list(items) == [10, 20, 30]  # reusable iterable

assert list(range(5, 0, -2)) == [5, 3, 1]
assert list(enumerate(["a", "b"], 1)) == [(1, "a"), (2, "b")]
assert list(zip(["a", "b"], [1, 2])) == [("a", 1), ("b", 2)]
# zip normally truncates to the shortest iterable; strict=True catches mismatch.
try:
    list(zip([1, 2], [3], strict=True))
except ValueError:
    print("Mismatched lengths detected")
else:
    raise AssertionError("Expected ValueError")

assert list(map(int, ["1", "2"])) == [1, 2]
assert list(filter(lambda x: x > 0, [-1, 0, 2])) == [2]
assert any(x > 2 for x in items)
assert all(x > 0 for x in items)
assert all([]) and not any([])
assert list(reversed(items)) == [30, 20, 10]
assert min([], default=0) == 0
assert sum(items) == 60

# Comprehensions: list, set, dict, generator expression.
assert [x*x for x in range(4)] == [0, 1, 4, 9]
assert {x % 2 for x in range(4)} == {0, 1}
assert {x: x*x for x in range(3)} == {0: 0, 1: 1, 2: 4}
squares = (x*x for x in range(4))
assert sum(squares) == 14
assert list(squares) == []
print("Iteration and built-ins: checks passed")
