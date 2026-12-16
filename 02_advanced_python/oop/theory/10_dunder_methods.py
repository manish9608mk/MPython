"""Python data model: representation, equality, hashing and operators.

__repr__ is developer-oriented; __str__ is user-oriented.
__eq__ compares values; unsupported operands return NotImplemented.
Equal hashable objects must have equal hashes. Do not hash mutable
value state. Defining __eq__ alone normally makes a class unhashable.
__len__ and __iter__ implement container protocols; __call__ makes
instances callable. Special methods are generally looked up on types.
"""
from dataclasses import dataclass

@dataclass(frozen=True)
class Vector:
    x: int
    y: int

    def __str__(self):
        return f"({self.x}, {self.y})"

    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x + other.x, self.y + other.y)

v = Vector(1, 2)
assert str(v) == "(1, 2)"
assert repr(v) == "Vector(x=1, y=2)"
assert v + Vector(3, 4) == Vector(4, 6)
assert hash(v) == hash(Vector(1, 2))
assert len({v, Vector(1, 2)}) == 1
assert Vector.__add__(v, 4) is NotImplemented

class Bag:
    def __init__(self, values):
        self._values = list(values)
    def __len__(self):
        return len(self._values)
    def __iter__(self):
        return iter(self._values)
    def __contains__(self, value):
        return value in self._values
    def __getitem__(self, index):
        return self._values[index]

bag = Bag([1, 2])
assert len(bag) == 2 and list(bag) == [1, 2]
assert 2 in bag and bag[0] == 1

class Multiplier:
    def __init__(self, factor):
        self.factor = factor
    def __call__(self, value):
        return self.factor * value

assert Multiplier(3)(4) == 12
print("Dunder methods: checks passed")
