"""Generators suspend execution and retain local state.

yield emits a value; send(value) resumes with a value for the yield
expression. Prime a generator with next() before sending non-None.
yield from delegates iteration and can receive a subgenerator return.
close() injects GeneratorExit; use finally for resource cleanup.
Generators are lazy, not automatically faster; they often reduce memory.
"""
def running_total():
    total = 0
    while True:
        value = yield total
        total += value

g = running_total()
assert next(g) == 0
assert g.send(4) == 4
assert g.send(3) == 7
g.close()

def inner():
    yield 1
    return 7

def outer():
    result = yield from inner()
    yield result

assert list(outer()) == [1, 7]

events = []
def resource():
    try:
        yield "open"
    finally:
        events.append("closed")

g = resource()
assert next(g) == "open"
g.close()
assert events == ["closed"]

# A generator expression is consumed once.
squares = (n*n for n in range(4))
assert sum(squares) == 14
assert list(squares) == []
print("Generator protocol: checks passed")
