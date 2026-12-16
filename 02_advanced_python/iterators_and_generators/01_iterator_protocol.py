"""Iterable vs iterator.

An iterable produces an iterator via iter(). An iterator returns itself
from iter() and supplies next() until StopIteration. Once exhausted,
a well-behaved iterator remains exhausted. Separate iterators over a
reusable iterable maintain independent state.
"""
class Countdown:
    def __init__(self, start):
        self.current = start
    def __iter__(self):
        return self
    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        result = self.current
        self.current -= 1
        return result

class ReusableCountdown:
    def __init__(self, start):
        self.start = start
    def __iter__(self):
        return Countdown(self.start)

it = Countdown(3)
assert iter(it) is it
assert next(it) == 3
assert list(it) == [2, 1]
assert list(it) == []
seq = ReusableCountdown(2)
assert list(seq) == list(seq) == [2, 1]
assert next(iter(seq)) == 2
print("Iterator protocol: checks passed")
