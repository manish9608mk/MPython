# Phase 01 — Python Fundamentals

[Back to main roadmap](../README.md) · [Python learning map](../00_overview/01_python_programming.ipynb) · [Collections map](../00_overview/02_data_structures_collections.ipynb)

This phase is a self-study course. The original lessons and projects are preserved. New numbered lessons fill gaps and explain why Python behaves the way it does. Python 3.10+ is required for the new material; Python 3.12 is a good choice for this repository. No third-party packages are needed here.

## Study order

| Module | Original material | New lessons |
| --- | --- | --- |
| 1. Basics | [hello](basics/hello.py), [Mad Libs](basics/mad_libs.py), [sequences](basics/sequences.py) | [Variables/types](basics/01_variables_and_types.py), [operators](basics/02_operators.py), [strings](basics/03_strings_in_depth.py), [references/copy](basics/04_references_and_copy.py), [input/debugging](basics/05_input_output_and_debugging.py) |
| 2. Lists | [Lessons 01–07](list/) | [Nested lists, sorting and cost](list/08_nested_lists_and_sorting.py) |
| 3. Tuples | [Lessons 01–02](tuples/) | [Hashability and unpacking](tuples/03_hashability_and_unpacking.py) |
| 4. Sets | [Lessons 01–03](sets/) | [Set algebra and frozenset](sets/04_set_operations_and_frozenset.py) |
| 5. Dictionaries | [Lessons 01–02](dictionary/) | [Nested dictionaries, grouping and comprehensions](dictionary/03_nested_dicts_and_comprehensions.py) |
| 6. Conditions | [Theory and exercises](conditionals/) | [Truthiness, short-circuit, match-case](conditionals/theory/05_truthiness_and_short_circuit.py) |
| 7. Loops | [Theory and exercises](loops/) | [Iteration and built-ins](loops/theory/05_iteration_and_builtins.py), [complexity](loops/theory/06_complexity_and_patterns.py) |
| 8. Collections | — | [Counter, defaultdict, deque, heapq, bisect](collections/) |
| 9. Problem solving | — | [Frequency, two pointers, sliding windows, prefix sums, search/sort](problem_solving/) |
| 10. Practice | — | [25 concept questions + 20 coding tasks + challenges](practice/01_questions.md), [concept answers](practice/03_concept_answers.md), [coding solutions](practice/02_solutions.py) |
| 11. Integrated project | — | [Student Record Manager and unit tests](projects/) |

## How to study (read → predict → run → modify → rebuild)

1. Read the explanation and predict the output before running.
2. Execute the examples and understand every assertion.
3. Change values and intentionally test boundary cases.
4. Solve the practice questions without reading answers.
5. Reimplement the integrated project without copying.
6. Explain the complexity and design choices in your own words.

## Run

From this phase directory:

    python3 basics/01_variables_and_types.py
    python3 collections/03_heapq_and_bisect.py
    python3 verify_new_lessons.py
    python3 projects/student_record_manager.py
    python3 -m unittest discover -s projects -v

The verifier executes the new noninteractive examples and the project unit tests. It does not run every old interactive exercise. Run old examples from their own folder as before. See [environment setup](../MIGRATION.md).

## Important clarification

- New lessons are supplied learning material, not proof of personal mastery.
- Python's object identity is not a portable memory-address contract.
- Set pop is arbitrary, not random; for loops can traverse unknown-length iterables.
- Nested loops are not automatically quadratic; count actual iterations.
- Authentication examples are educational, not production security.
- Functions appear here for readable practice; detailed function design, namespaces/LEGB, custom iterators, context managers, exception design, OOP and internals continue in [Phase 02](../02_advanced_python/).
- Trees, graphs, dynamic programming and full DSA coverage are beyond this foundation module.

## Exit checklist

- [ ] Explain types, conversions, operators, truthiness, identity and mutability.
- [ ] Select a suitable built-in collection and explain operation costs.
- [ ] Write comprehensions, loops and input validation independently.
- [ ] Solve all practice tasks and verify edge cases.
- [ ] Rebuild the student record manager and run its tests.

Do not mark these complete merely because the files exist.
