"""Argument binding, scope and closures — deeper reference.

Python passes object references by assignment. Mutating a passed mutable
object can affect the caller; rebinding the local name cannot.
A signature can distinguish positional-only (/), ordinary parameters,
keyword-only (*) and variadic arguments. inspect.signature exposes it.
"""
from inspect import signature
from functools import partial

def connect(host, /, port=443, *, timeout=5):
    return host, port, timeout

assert connect("localhost", timeout=2) == ("localhost", 443, 2)
assert str(signature(connect)) == "(host, /, port=443, *, timeout=5)"
try:
    connect(host="localhost")
except TypeError:
    pass
else:
    raise AssertionError("positional-only argument accepted")

def update(items):
    items.append(2)
    items = [99]
    return items

values = [1]
assert update(values) == [99]
assert values == [1, 2]

# LEGB: local, enclosing, global, builtins. Assignment makes a name
# local unless declared global or nonlocal. Reading it before binding
# raises UnboundLocalError, a subclass of NameError.
def counter():
    total = 0
    def increment():
        nonlocal total
        total += 1
        return total
    return increment

a, b = counter(), counter()
assert (a(), a(), b()) == (1, 2, 1)

# Closures capture bindings, not snapshots of values.
late = [lambda: i for i in range(3)]
fixed = [lambda i=i: i for i in range(3)]
assert [f() for f in late] == [2, 2, 2]
assert [f() for f in fixed] == [0, 1, 2]

def apply_twice(function, value):
    return function(function(value))

assert apply_twice(lambda n: n + 1, 3) == 5
assert partial(pow, 2)(5) == 32
assert signature(connect).bind("host", timeout=1).arguments == {
    "host": "host", "timeout": 1
}
print("Binding and signatures: checks passed")
