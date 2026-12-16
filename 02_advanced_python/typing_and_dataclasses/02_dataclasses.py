"""Dataclasses generate common methods for data-oriented classes.

field(default_factory=...) creates independent mutable defaults.
frozen=True restricts field assignment but does not deep-freeze objects.
order=True adds ordering methods; slots=True can reduce instance overhead.
__post_init__ supports validation after generated __init__.
"""
from dataclasses import dataclass, field, replace, asdict

@dataclass
class Cart:
    owner: str
    items: list[str] = field(default_factory=list)

a, b = Cart("A"), Cart("B")
a.items.append("book")
assert b.items == []

@dataclass(frozen=True, order=True, slots=True)
class Price:
    cents: int
    def __post_init__(self):
        if type(self.cents) is not int or self.cents < 0:
            raise ValueError("nonnegative integer cents required")

p = Price(100)
assert p < Price(200)
assert replace(p, cents=150) == Price(150)
assert asdict(p) == {"cents": 100}
assert hash(p) == hash(Price(100))
try:
    Price(-1)
except ValueError:
    pass
else:
    raise AssertionError("invalid price accepted")
print("Dataclasses: checks passed")
