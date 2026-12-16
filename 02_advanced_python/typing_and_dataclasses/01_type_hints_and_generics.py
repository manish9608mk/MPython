"""Type annotations document contracts and support static checking.

Annotations do not automatically enforce types at runtime.
Use T for a relationship between input/output types, not merely Any.
Optional[T] means T | None, not an optional argument.
Protocol describes structural compatibility for static checkers.
"""
from typing import TypeVar, Generic, Protocol, Literal, Callable, TypedDict
from collections.abc import Sequence

T = TypeVar("T")

def first(values: Sequence[T]) -> T | None:
    return values[0] if values else None

class Box(Generic[T]):
    def __init__(self, value: T):
        self.value = value
    def get(self) -> T:
        return self.value

class Reader(Protocol):
    def read(self) -> str: ...

class MemoryReader:
    def read(self) -> str:
        return "data"

def read_all(reader: Reader) -> str:
    return reader.read()

class User(TypedDict):
    name: str
    active: bool

def transform(value: int, function: Callable[[int], int]) -> int:
    return function(value)

def mode_name(mode: Literal["read", "write"]) -> str:
    return mode.upper()

user: User = {"name": "Asha", "active": True}
assert first([1, 2]) == 1 and first([]) is None
assert Box[str]("hello").get() == "hello"
assert read_all(MemoryReader()) == "data"
assert transform(3, lambda x: x + 1) == 4
assert mode_name("read") == "READ"
# Run a static checker separately; these asserts test behavior only.
print("Type hints and generics: runtime checks passed")
