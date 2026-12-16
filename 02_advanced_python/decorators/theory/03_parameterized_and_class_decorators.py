"""Decorator design: factory, wraps, stacking and class decorators.

@outer above @inner means f = outer(inner(f)).
Decorator expressions are evaluated when the definition executes.
functools.wraps preserves metadata and __wrapped__; it does not
automatically fix behavior or turn synchronous wrappers into async ones.
"""
from functools import wraps, lru_cache
from inspect import signature

def repeat(times):
    if times < 1:
        raise ValueError("times must be positive")
    def decorate(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            for _ in range(times):
                result = function(*args, **kwargs)
            return result
        return wrapper
    return decorate

calls = []
@repeat(3)
def record(value):
    """Record a value."""
    calls.append(value)
    return value

assert record(4) == 4 and calls == [4, 4, 4]
assert record.__name__ == "record"
assert str(signature(record)) == "(value)"

def surround(left, right):
    def decorate(function):
        @wraps(function)
        def wrapper():
            return left + function() + right
        return wrapper
    return decorate

@surround("[", "]")
@surround("(", ")")
def message():
    return "x"

assert message() == "[(x)]"

def tagged(cls):
    cls.tag = "example"
    return cls

@tagged
class Report:
    pass

assert Report.tag == "example"

@lru_cache(maxsize=8)
def square(n):
    return n * n

assert square(5) == square(5) == 25
assert square.cache_info().hits == 1
square.cache_clear()
# Cache only suitable deterministic work with hashable arguments.
# Repetition is unsafe for operations with non-idempotent side effects.
print("Decorator design: checks passed")
