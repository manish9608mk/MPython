# Phase 02 — Advanced Python

[Back to repository](../README.md) · [Python learning map](../00_overview/01_python_programming.ipynb) · [OOP map](../00_overview/03_oop_advanced_python.ipynb) · [File and error handling map](../00_overview/04_file_handling_error_handling.ipynb)

Permanent reference library, not a beginner course. Original notes and projects are preserved. The extension files deepen gaps identified in the overview and contain runnable examples, common pitfalls and assertions. Read only what you need to revise or learn. Repository coverage does not imply personal mastery.

## Topic index

| Area | Existing reference | Added depth |
| --- | --- | --- |
| Functions | [Theory](functions/theory/), [exercises](functions/question/) | [Binding and signatures](functions/theory/10_binding_and_signatures.py), [recursion limits](functions/theory/11_recursion_limits.py) |
| OOP | [Theory](oop/theory/), [movie booking](oop/project/) | [Class methods and properties](oop/theory/08_class_methods_and_properties.py), [composition/MRO](oop/theory/09_composition_and_mro.py), [dunder methods](oop/theory/10_dunder_methods.py), [descriptors](oop/theory/11_attribute_lookup_and_descriptors.py), [object/class creation](oop/theory/12_object_creation_and_metaclasses.py) |
| Decorators | [Theory and projects](decorators/) | [Factories, wraps, stacking, class decorators, lru_cache](decorators/theory/03_parameterized_and_class_decorators.py) |
| Iterators and generators | [Phase 01 iteration](../01_python_fundamentals/loops/theory/05_iteration_and_builtins.py), [yield](functions/theory/08_generator_yield.py) | [Iterator protocol](iterators_and_generators/01_iterator_protocol.py), [generator protocol](iterators_and_generators/02_generator_protocol.py) |
| Context managers | Existing with-open examples | [Custom managers and ExitStack](context_managers/01_context_protocol.py) |
| Typing and dataclasses | Type annotations in OOP examples | [Hints, generics, protocols](typing_and_dataclasses/01_type_hints_and_generics.py), [dataclasses](typing_and_dataclasses/02_dataclasses.py) |
| Files | [Theory and practical](file_handling/) | [Pathlib and chunks](file_handling/practical/06_pathlib_and_chunk_processing.py), [CSV report pipeline](file_handling/practical/07_csv_report_pipeline.py) |
| Exceptions | [Theory and YouTube Manager](exception_handling/) | [Hierarchy, chaining, bounded retry](exception_handling/theory/03_exception_design.py) |
| JSON | [Original lessons](json/) | [Validation and serialization](json/02_validation_and_serialization.py) |
| Concurrency | New topic | [Threads and locks](concurrency/01_threading_and_locks.py), [processes and executors](concurrency/02_processes_and_executors.py), [asyncio and cancellation](concurrency/03_asyncio_and_cancellation.py) |
| Python internals | New topic | [Memory and GC](python_internals/01_memory_and_garbage_collection.py), [bytecode and GIL](python_internals/02_execution_and_gil.py) |
| Performance | New topic | [timeit, cProfile, tracemalloc](performance/01_measurement_and_profiling.py) |
| Standard library | Existing math, collections in Phase 01 | [functools/itertools/operator](standard_library/01_functools_and_itertools.py), [datetime/regex/CSV](standard_library/02_datetime_regex_csv.py) |

## Run

Python 3.10+; Python 3.12 recommended for consistency with Phase 01. New examples use the standard library only. From this folder:

    python3 verify_new_lessons.py

Individual scripts can be run directly, for example:

    python3 oop/theory/11_attribute_lookup_and_descriptors.py
    python3 concurrency/02_processes_and_executors.py

The verification runner executes the new noninteractive files in subprocesses with timeouts. It does not run all legacy interactive programs or static type checkers. New file examples use temporary directories; concurrency examples use local simulated work, not network services. Existing scripts may write files in their current working directory; run those in a suitable scratch directory.

## Important distinctions

- Annotations are not runtime validation.
- __init__ initializes an existing instance; __new__ constructs/returns it.
- Abstract methods may have implementations; subclasses must provide concrete implementations unless inherited appropriately.
- GIL behavior depends on implementation/build; locks are still needed for shared invariants.
- Async is concurrency, not automatic CPU parallelism.
- Profiling measurements vary by environment; do not assert fixed speedups.
- Authentication decorators in the original lessons are illustrative, not production security.

## Related future work

Packaging, linting, static checking, pytest, structured logging configuration and CI belong in Phase 04. Production async HTTP/database integration belongs in later API/backend phases. More advanced standard-library tools, async streams/task groups and deeper profiling remain possible extensions. This is not an exhaustive language specification.
