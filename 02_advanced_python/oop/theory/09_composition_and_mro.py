"""Composition, aggregation, duck typing and cooperative inheritance.

Composition means an object delegates to components. Aggregation
describes references to independently existing components; Python
does not enforce UML ownership/lifetime rules.
Inheritance models substitutability. Multiple inheritance uses C3 MRO.
super() means the next implementation in the MRO, not always a parent.
"""
from abc import ABC, abstractmethod

class Formatter(ABC):
    @abstractmethod
    def format(self, value):
        # Abstract methods may provide a reusable implementation.
        return str(value)

class Plain(Formatter):
    def format(self, value):
        return super().format(value)

class Reporter:
    def __init__(self, formatter):
        self.formatter = formatter
    def report(self, value):
        return self.formatter.format(value)

class Brackets:
    def format(self, value):
        return f"[{value}]"

assert Reporter(Plain()).report(5) == "5"
assert Reporter(Brackets()).report(5) == "[5]"  # duck typing

class Root:
    def trace(self):
        return ["Root"]

class Left(Root):
    def trace(self):
        return ["Left"] + super().trace()

class Right(Root):
    def trace(self):
        return ["Right"] + super().trace()

class Both(Left, Right):
    def trace(self):
        return ["Both"] + super().trace()

assert Both().trace() == ["Both", "Left", "Right", "Root"]
assert [c.__name__ for c in Both.__mro__] == [
    "Both", "Left", "Right", "Root", "object"
]
print("Composition and MRO: checks passed")
