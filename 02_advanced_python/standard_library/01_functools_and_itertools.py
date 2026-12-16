"""Reusable standard-library tools for functional composition.

partial pre-binds arguments; reduce folds an iterable.
itertools functions are generally lazy. groupby groups consecutive
equal keys, not all equal keys across an unsorted iterable.
islice avoids materializing an entire iterable.
"""
from functools import partial, reduce, singledispatch
from itertools import chain, islice, count, groupby, combinations, accumulate
from operator import add

assert partial(pow, 2)(3) == 8
assert reduce(add, [1, 2, 3], 0) == 6
assert list(chain([1, 2], [3])) == [1, 2, 3]
assert list(islice(count(10), 3)) == [10, 11, 12]
assert list(combinations("ABC", 2)) == [("A", "B"), ("A", "C"), ("B", "C")]
assert list(accumulate([1, 2, 3])) == [1, 3, 6]
assert [(k, list(g)) for k, g in groupby("aaba")] == [
    ("a", ["a", "a"]), ("b", ["b"]), ("a", ["a"])
]

@singledispatch
def describe(value):
    return "other"

@describe.register(int)
def _(value):
    return "integer"

assert describe(2) == "integer" and describe("2") == "other"
print("Functional library tools: checks passed")
