"""Run the Phase 04 additions. No global environment changes."""
import argparse
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
PROJECT = ROOT / "packaging" / "example_project"

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dev", action="store_true")
    args = parser.parse_args()
    if sys.version_info < (3, 10):
        raise SystemExit("Python 3.10+ required")
    passed = failed = 0
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")

    def run(label, command, cwd=ROOT, custom_env=None, timeout=60):
        nonlocal passed, failed
        try:
            result = subprocess.run(command, cwd=cwd, env=custom_env or env,
                                    text=True, capture_output=True, timeout=timeout)
        except (OSError, subprocess.TimeoutExpired) as error:
            print(f"[FAIL] {label}: {error}")
            failed += 1
            return
        if result.returncode == 0:
            print(f"[PASS] {label}")
            passed += 1
        else:
            print(f"[FAIL] {label}\n{result.stdout}\n{result.stderr}")
            failed += 1

    python = sys.executable
    with TemporaryDirectory(prefix="mpython-tools-") as temp:
        folder = Path(temp)
        run("Logging/configuration", [python, "-B", str(ROOT/"python_tools/02_logging_and_configuration.py")])
        run("Isolated Git workflow", [python, "-B", str(ROOT/"git_and_github/03_isolated_git_lab.py")])
        run("Git conflict and recovery", [python, "-B", str(ROOT/"git_and_github/05_conflict_and_recovery_lab.py")])
        # Explicit source-path test exercises package imports without install.
        source_env = dict(env, PYTHONPATH=str(PROJECT/"src"))
        run("Package core/import", [python, "-B", "-c",
            "from mpython_totals import read_totals; assert read_totals(['a:1','a:2']) == {'a':3}"],
            cwd=folder, custom_env=source_env)
        sample = folder/"sample.txt"
        sample.write_text("food:5\nfood:7\n", encoding="utf-8")
        run("Module CLI", [python, "-B", "-c",
            "import subprocess,sys,json; p=subprocess.run([sys.executable,'-m','mpython_totals',sys.argv[1]],capture_output=True,text=True,check=True); assert json.loads(p.stdout)=={'food':12}",
            str(sample)], cwd=folder, custom_env=source_env)
        if args.dev:
            run("Dependency consistency", [python,"-m","pip","check"])
            dev_env = dict(env, COVERAGE_FILE=str(folder/".coverage"))
            run("pytest and coverage", [python,"-m","pytest","-p","no:cacheprovider",
                "--cov=mpython_totals","--cov-report=term-missing"], cwd=PROJECT, custom_env=dev_env)
            run("Ruff lint", [python,"-m","ruff","check","--no-cache","."], cwd=PROJECT)
            run("Ruff formatting", [python,"-m","ruff","format","--check","--no-cache","."], cwd=PROJECT)
            run("mypy", [python,"-m","mypy","--cache-dir",str(folder/"mypy-cache")], cwd=PROJECT)
            # Build in a temporary copy so setuptools cannot write to the source tree.
            import shutil
            copy = folder/"package"
            shutil.copytree(PROJECT,copy,ignore=shutil.ignore_patterns(
                "*.egg-info","__pycache__",".venv",".pytest_cache",".mypy_cache",".ruff_cache","build","dist",".coverage"))
            run("Wheel and sdist build", [python,"-m","build","--outdir",str(folder/"dist")], cwd=copy, timeout=180)
        else:
            print("[SKIP] Optional dev toolchain (run --dev after installing dev extras)")
    print(f"SUMMARY: PASS={passed} FAIL={failed} SKIP={0 if args.dev else 1}")
    return int(failed != 0)

if __name__ == "__main__":
    raise SystemExit(main())
