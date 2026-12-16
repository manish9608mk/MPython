"""Processes have separate address spaces and can execute CPU work in parallel.

ProcessPoolExecutor serializes arguments/results; overhead can dominate
small tasks. Worker functions should be importable at module level.
Use the main guard, especially on macOS/Windows with spawn.
"""
from concurrent.futures import ProcessPoolExecutor
from multiprocessing import get_context

def sum_squares(n):
    return sum(i*i for i in range(n))

def main():
    inputs = [10, 20, 30]
    with ProcessPoolExecutor(max_workers=2, mp_context=get_context("spawn")) as pool:
        results = list(pool.map(sum_squares, inputs))
    assert results == [sum_squares(n) for n in inputs]
    print("Multiprocessing: checks passed")

if __name__ == "__main__":
    main()
