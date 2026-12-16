"""Variables, objects and built-in types.

A name is a reference to an object, not a box containing a fixed type.
Python is dynamically typed: a name can be rebound to another type.
Objects have a type, value and identity.

int: arbitrary-precision integer (limited by available memory).
float: binary floating-point approximation, not exact decimal money.
complex: real and imaginary parts; bool: True/False (a subclass of int).
str: immutable Unicode text; None: absence of a value.
list/dict/set: mutable containers; tuple: immutable sequence.

Naming: snake_case for variables, UPPER_CASE for constants by convention.
Avoid shadowing built-ins such as list, str and sum.
"""

age = 20
temperature = 24.5
name = "Python"
active = True
result = None
number = 2 + 3j

for value in (age, temperature, name, active, result, number):
    print(repr(value), type(value).__name__)

# Conversion is explicit; input() always returns str.
assert int("42") == 42
assert int(-3.9) == -3  # truncates toward zero
assert float("2.5") == 2.5
assert str(42) == "42"
assert bool("False") is True  # nonempty string, not boolean parsing
assert isinstance(True, int)
assert type(True) is bool

# Invalid conversion raises ValueError. Handle it at the input boundary.
try:
    int("four")
except ValueError:
    print("Not a valid integer")

# Rebinding is not mutation.
x = 10
y = x
x = "ten"
assert y == 10

# Floating point: compare using a tolerance.
from math import isclose
from decimal import Decimal

assert isclose(0.1 + 0.2, 0.3)
assert Decimal("0.1") + Decimal("0.2") == Decimal("0.3")

# Practice: predict bool([]), int("3.0"), type(1 / 1).
# Answers: False, ValueError, float.
print("Variables and types: checks passed")
