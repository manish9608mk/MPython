"""Context managers implement acquisition and cleanup.

with calls __enter__, binds its return value, then calls __exit__
after the body, even if the body raises. Truthy __exit__ suppresses
the exception; None/False propagates it. If __enter__ fails, its
own __exit__ is not called. Handle partial acquisition inside __enter__.
"""
from contextlib import contextmanager, ExitStack

class Resource:
    def __init__(self, events):
        self.events = events
    def __enter__(self):
        self.events.append("open")
        return self
    def __exit__(self, exc_type, exc, traceback):
        self.events.append("close")
        return False

events = []
try:
    with Resource(events):
        raise ValueError("example")
except ValueError:
    pass
assert events == ["open", "close"]

@contextmanager
def managed(events, name):
    events.append("open " + name)
    try:
        yield name
    finally:
        events.append("close " + name)

events = []
with ExitStack() as stack:
    assert stack.enter_context(managed(events, "a")) == "a"
    stack.enter_context(managed(events, "b"))
assert events == ["open a", "open b", "close b", "close a"]
print("Context managers: checks passed")
