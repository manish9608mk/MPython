"""Threads share process memory.

Useful for blocking I/O; ordinary GIL-enabled CPython generally does
not execute multiple threads' Python bytecode simultaneously.
The GIL does not make multi-step application operations atomic.
Protect shared invariants with a lock. Never depend on thread order.
"""
from threading import Thread, Lock
from concurrent.futures import ThreadPoolExecutor

def main():
    state = {"count": 0}
    lock = Lock()

    def increment():
        for _ in range(1000):
            with lock:
                state["count"] += 1

    threads = [Thread(target=increment) for _ in range(4)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    assert state["count"] == 4000

    # map returns results in input order, not completion order.
    with ThreadPoolExecutor(max_workers=3) as executor:
        assert list(executor.map(lambda x: x*x, range(5))) == [0, 1, 4, 9, 16]
    print("Threading: checks passed")

if __name__ == "__main__":
    main()
