"""Execution model and the GIL.

Python source is compiled to code objects; CPython executes bytecode.
Bytecode instructions are implementation/version dependent.
The usual GIL-enabled CPython build permits one thread at a time to
execute Python bytecode per interpreter. Native extensions may release
the GIL. Free-threaded CPython builds exist from Python 3.13 onward;
do not infer thread safety or performance from the version alone.
"""
import dis
import platform
import sys

def add(a, b):
    return a + b

assert add(2, 3) == 5
assert add.__code__.co_argcount == 2
print("Implementation:", platform.python_implementation())
print("Version:", platform.python_version())
probe = getattr(sys, "_is_gil_enabled", None)
if probe is not None:
    print("GIL enabled:", probe())
else:
    print("GIL state probe unavailable on this build")
dis.dis(add)
# Use locks for shared invariants; use processes or appropriate native
# libraries for CPU parallelism; benchmark the actual workload.
print("Execution model: checks passed")
