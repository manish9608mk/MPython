# Debugging Python effectively

Reproduce with the smallest failing input, inspect the exception type and traceback, identify the first relevant application frame, then validate assumptions. Write a failing test before the fix whenever possible.

## Interactive debugger

Use breakpoint() inside a temporary copy of your code or python -m pdb path/to/script.py. The default debugger supports n (next line), s (step into), c (continue), p expression, pp expression, l (list), w (stack), u/d (up/down) and q (quit). Debugger expressions execute code; never evaluate unknown/untrusted input. Remove accidental breakpoints before commits.

In VS Code or PyCharm, select the correct interpreter and working directory, add a breakpoint, inspect locals, step into functions and examine the call stack. Avoid placing secrets in shared launch configurations. Notebook kernels can retain state from prior cells; restart and run all to check reproducibility.

## Typical errors

ImportError/ModuleNotFoundError: inspect interpreter, installed distribution, package context and shadowing filenames. AttributeError: inspect actual object/type. TypeError: inspect signature and argument types. ValueError: check the input domain. Logic errors: compare intermediate values to expected invariants. Concurrency errors: reproduce with deterministic synchronization rather than relying on sleep.

A debugger explains what happened. Profiling measures where time/memory goes; see [Phase 02 measurement](../../02_advanced_python/performance/01_measurement_and_profiling.py).

## Practice

Run the [reference package](../packaging/example_project/) tests with python -m pytest -x -vv. For a disposable intentionally failing case, use --pdb to stop at the failure. Revert the temporary change before continuing. Do not deliberately break the main repository just to practice.
