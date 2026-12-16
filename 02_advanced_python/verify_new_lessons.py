"""Run the new Phase 02 examples without external services or packages."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
LESSONS = [
    "functions/theory/10_binding_and_signatures.py",
    "functions/theory/11_recursion_limits.py",
    "oop/theory/08_class_methods_and_properties.py",
    "oop/theory/09_composition_and_mro.py",
    "oop/theory/10_dunder_methods.py",
    "oop/theory/11_attribute_lookup_and_descriptors.py",
    "oop/theory/12_object_creation_and_metaclasses.py",
    "decorators/theory/03_parameterized_and_class_decorators.py",
    "iterators_and_generators/01_iterator_protocol.py",
    "iterators_and_generators/02_generator_protocol.py",
    "context_managers/01_context_protocol.py",
    "typing_and_dataclasses/01_type_hints_and_generics.py",
    "typing_and_dataclasses/02_dataclasses.py",
    "file_handling/practical/06_pathlib_and_chunk_processing.py",
    "file_handling/practical/07_csv_report_pipeline.py",
    "exception_handling/theory/03_exception_design.py",
    "json/02_validation_and_serialization.py",
    "concurrency/01_threading_and_locks.py",
    "concurrency/02_processes_and_executors.py",
    "concurrency/03_asyncio_and_cancellation.py",
    "python_internals/01_memory_and_garbage_collection.py",
    "python_internals/02_execution_and_gil.py",
    "performance/01_measurement_and_profiling.py",
    "standard_library/01_functools_and_itertools.py",
    "standard_library/02_datetime_regex_csv.py",
]

def main():
    if sys.version_info < (3, 10):
        raise SystemExit("Python 3.10+ required")
    passed = failed = 0
    for lesson in LESSONS:
        try:
            result = subprocess.run([sys.executable, "-B", str(ROOT / lesson)],
                                    cwd=ROOT, capture_output=True,
                                    text=True, timeout=30)
        except subprocess.TimeoutExpired:
            print(f"[FAIL] {lesson}: timeout")
            failed += 1
            continue
        if result.returncode == 0:
            print(f"[PASS] {lesson}")
            passed += 1
        else:
            print(f"[FAIL] {lesson}\n{result.stdout}\n{result.stderr}")
            failed += 1
    print(f"SUMMARY: PASS={passed} FAIL={failed}")
    return int(failed != 0)

if __name__ == "__main__":
    raise SystemExit(main())
