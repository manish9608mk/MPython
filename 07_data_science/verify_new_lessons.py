"""Verify Phase 07 additions without changing datasets or installing packages."""
import argparse
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
STATS = "statistics/01_probability_and_inference.py"
ARRAYS = [
    "numpy/theory/13_memory_and_numerical_stability.py",
    "pandas/theory/16_validated_data_pipeline.py",
]
ML = [
    "machine_learning/02_classification_pipeline.py",
    "machine_learning/03_regression_and_splits.py",
    "machine_learning/04_clustering_and_pca.py",
]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--arrays",action="store_true",help="run NumPy and Pandas labs")
    parser.add_argument("--ml",action="store_true",help="also run array and scikit-learn labs")
    args = parser.parse_args()
    if sys.version_info < (3,10):
        raise SystemExit("Python 3.10+ required")
    passed = failed = skipped = 0
    env = dict(os.environ,PYTHONDONTWRITEBYTECODE="1",OMP_NUM_THREADS="1",
               OPENBLAS_NUM_THREADS="1",MKL_NUM_THREADS="1",VECLIB_MAXIMUM_THREADS="1")
    try:
        for relative in [STATS,*ARRAYS,*ML]:
            path = ROOT / relative
            compile(path.read_text(encoding="utf-8"),str(path),"exec")
        print("[PASS] Syntax of six new lab scripts")
        passed += 1
    except (OSError,SyntaxError) as error:
        print(f"[FAIL] Syntax: {error}")
        failed += 1
    jobs = [(STATS,True)] + [(p,args.arrays or args.ml) for p in ARRAYS] + [(p,args.ml) for p in ML]
    for relative,enabled in jobs:
        if not enabled:
            print(f"[SKIP] {relative} (optional dependency check)")
            skipped += 1
            continue
        try:
            # Execute from the script's folder. Avoid phase directory names
            # such as numpy/ and pandas/ becoming import candidates.
            path = ROOT / relative
            result = subprocess.run([sys.executable,"-B",str(path)],cwd=path.parent,
                                    env=env,capture_output=True,text=True,timeout=120)
            if result.returncode:
                raise RuntimeError(result.stdout+"\n"+result.stderr)
            print(result.stdout.strip())
            print(f"[PASS] {relative}")
            passed += 1
        except (OSError,RuntimeError,subprocess.TimeoutExpired) as error:
            print(f"[FAIL] {relative}: {error}")
            failed += 1
    print(f"SUMMARY: PASS={passed} FAIL={failed} SKIP={skipped}")
    return int(failed != 0)

if __name__ == "__main__":
    raise SystemExit(main())
