"""Tuples: fixed sequences, unpacking and hashability.

A tuple can be a dictionary key only when all its elements are hashable.
Hashable objects must keep a stable hash and equal objects must hash equally.
A tuple is not automatically hashable just because it is immutable.
"""

single = (42,)
assert isinstance(single, tuple)
assert isinstance((42), int)
first, *middle, last = (1, 2, 3, 4)
assert (first, middle, last) == (1, [2, 3], 4)
x, y = 10, 20
x, y = y, x
assert (x, y) == (20, 10)
coordinates = {(2, 3): "occupied"}
assert coordinates[(2, 3)] == "occupied"
try:
    hash((1, [2]))
except TypeError:
    print("A tuple containing a list is not hashable")
else:
    raise AssertionError("Expected TypeError")
# Named fields can make a fixed record more readable.
from collections import namedtuple
Point = namedtuple("Point", "x y")
p = Point(2, 3)
assert p.x == 2 and p[1] == 3
print("Tuples: checks passed")
