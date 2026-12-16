"""Object lifetime and memory: language vs implementation.

Python guarantees object semantics, not a particular reclamation time.
CPython uses reference counting plus cyclic garbage collection.
Other implementations may differ. A weak reference does not keep an
object alive. del removes a binding, not necessarily an object.
sys.getsizeof reports shallow size, not the full referenced graph.
"""
import gc
import sys
import weakref

class Node:
    pass

def main():
    node = Node()
    alias = node
    reference = weakref.ref(node)
    del node
    assert reference() is alias
    del alias
    gc.collect()
    # No assertion about immediate reclamation across implementations.
    print("Weak reference after collection:", reference())

    a = Node()
    a.link = a
    cycle = weakref.ref(a)
    del a
    gc.collect()
    print("Cycle after collection:", cycle())

    nested = [[1, 2, 3]]
    print("Shallow outer size:", sys.getsizeof(nested))
    print("Shallow inner size:", sys.getsizeof(nested[0]))
    assert isinstance(sys.getsizeof(nested), int)
    # Avoid relying on exact counts: temporaries and implementation
    # details affect sys.getrefcount; some objects are immortal.
    if hasattr(sys, "getrefcount"):
        print("Illustrative refcount:", sys.getrefcount(nested))
    print("Memory model: checks passed")

if __name__ == "__main__":
    main()
