"""Measure before optimizing.

timeit repeats small benchmarks; cProfile attributes cumulative and
self time to calls; tracemalloc tracks Python memory allocations.
Timing varies by machine. Assert correctness, not a speed threshold.
tracemalloc is not a full process RSS or native-memory measurement.
"""
import cProfile
import io
import pstats
import timeit
import tracemalloc

def total_squares(n):
    return sum(x*x for x in range(n))

assert total_squares(4) == 14
samples = timeit.repeat(lambda: total_squares(1000), number=20, repeat=3)
print("Best seconds for 20 calls:", min(samples))
profile = cProfile.Profile()
profile.runcall(total_squares, 1000)
stream = io.StringIO()
pstats.Stats(profile, stream=stream).sort_stats("cumulative").print_stats(5)
print(stream.getvalue())
tracemalloc.start()
try:
    values = list(range(1000))
    current, peak = tracemalloc.get_traced_memory()
    assert len(values) == 1000 and peak >= current >= 0
    print("Traced bytes:", current, peak)
finally:
    tracemalloc.stop()
print("Profiling: checks passed")
