"""Verify only the newly added Phase 01 examples.

Run from any directory: python3 path/to/verify_new_lessons.py
No external dependencies, no network, no interactive input.
Old interactive exercises are deliberately excluded.
"""

from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
LESSONS = [
    "basics/01_variables_and_types.py",
    "basics/02_operators.py",
    "basics/03_strings_in_depth.py",
    "basics/04_references_and_copy.py",
    "basics/05_input_output_and_debugging.py",
    "list/08_nested_lists_and_sorting.py",
    "tuples/03_hashability_and_unpacking.py",
    "sets/04_set_operations_and_frozenset.py",
    "dictionary/03_nested_dicts_and_comprehensions.py",
    "conditionals/theory/05_truthiness_and_short_circuit.py",
    "loops/theory/05_iteration_and_builtins.py",
    "loops/theory/06_complexity_and_patterns.py",
    "collections/01_counter_and_defaultdict.py",
    "collections/02_deque_stack_and_queue.py",
    "collections/03_heapq_and_bisect.py",
    "problem_solving/01_frequency_and_two_pointers.py",
    "problem_solving/02_sliding_window_and_prefix_sum.py",
    "problem_solving/03_search_and_sorting.py",
    "practice/02_solutions.py",
]


def main():
    if sys.version_info < (3, 10):
        raise SystemExit("Python 3.10 or newer required")
    commands = [[sys.executable, "-B", str(ROOT / lesson)] for lesson in LESSONS]
    commands.append([sys.executable, "-B", "-m", "unittest", "discover",
                     "-s", str(ROOT / "projects"), "-v"])
    passed = failed = 0
    for index, command in enumerate(commands):
        label = LESSONS[index] if index < len(LESSONS) else "Student manager unit tests"
        try:
            result = subprocess.run(command, cwd=ROOT, capture_output=True,
                                    text=True, timeout=15)
        except subprocess.TimeoutExpired:
            print(f"[FAIL] {label}: timeout")
            failed += 1
            continue
        if result.returncode == 0:
            print(f"[PASS] {label}")
            passed += 1
        else:
            print(f"[FAIL] {label}\n{result.stdout}\n{result.stderr}")
            failed += 1
    print(f"SUMMARY: PASS={passed} FAIL={failed}")
    return int(failed != 0)


if __name__ == "__main__":
    raise SystemExit(main())
