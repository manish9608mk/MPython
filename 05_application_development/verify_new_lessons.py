"""Phase 05 isolated checks; never call a live AI or cloud service."""
import argparse
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
API = ROOT / "fastapi/task_api"
DASHBOARD = ROOT / "streamlit/project/07_reference_dashboard"
AI = ROOT / "gemini_ai/02_structured_response"

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--apps", action="store_true")
    args = parser.parse_args()
    passed = failed = 0
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    env.pop("MPYTHON_ENABLE_LIVE_AI", None)
    env.pop("GEMINI_API_KEY", None)
    env.pop("GOOGLE_API_KEY", None)

    def check(label, operation):
        nonlocal passed, failed
        try:
            operation()
        except Exception as error:
            print(f"[FAIL] {label}: {error}")
            failed += 1
        else:
            print(f"[PASS] {label}")
            passed += 1

    def run(*command, cwd, custom_env=env):
        result = subprocess.run([sys.executable, "-B", *command],cwd=cwd,
                                env=custom_env,capture_output=True,text=True,timeout=120)
        if result.returncode:
            raise RuntimeError(result.stdout+"\n"+result.stderr)
        if result.stdout.strip():
            print(result.stdout.strip())

    def syntax():
        paths = sorted(p for root in (API,DASHBOARD,AI) for p in root.rglob("*.py")
                       if "__pycache__" not in p.parts)
        if not paths:
            raise AssertionError("No files found")
        for path in paths:
            compile(path.read_text(encoding="utf-8"),str(path),"exec")
        print(f"Compiled {len(paths)} Python files")

    def layout():
        for path in (API/"alembic.ini",API/"migrations/env.py",
                     API/"migrations/versions/0001_initial.py",
                     API/"migrations/script.py.mako",DASHBOARD/"pages/01_summary.py",
                     AI/"live_example.py",ROOT/"requirements-labs.txt"):
            if not path.is_file():
                raise AssertionError(f"Missing file: {path}")

    def migrations():
        with TemporaryDirectory(prefix="mpython-migration-") as directory:
            db = Path(directory)/"migration.db"
            migration_env = dict(env,MPYTHON_DATABASE_URL=f"sqlite:///{db}")
            def names():
                from contextlib import closing
                with closing(sqlite3.connect(db)) as connection:
                    return {row[0] for row in connection.execute("SELECT name FROM sqlite_master WHERE type='table'")}
            run("-m","alembic","upgrade","head",cwd=API,custom_env=migration_env)
            assert {"users","tasks","alembic_version"} <= names()
            run("-m","alembic","downgrade","base",cwd=API,custom_env=migration_env)
            assert not ({"users","tasks"} & names())
            run("-m","alembic","upgrade","head",cwd=API,custom_env=migration_env)
            assert {"users","tasks"} <= names()

    check("New Python syntax",syntax)
    check("Reference project layout",layout)
    if args.apps:
        check("FastAPI HTTP integration",lambda:run("-m","pytest","-q","-p","no:cacheprovider","tests",cwd=API))
        check("Alembic migration round trip",migrations)
        check("Streamlit forms and navigation",lambda:run("-m","pytest","-q","-p","no:cacheprovider","test_dashboard.py",cwd=DASHBOARD))
        check("AI structured output and conversation",lambda:run("-m","pytest","-q","-p","no:cacheprovider","test_reference.py",cwd=AI))
    else:
        print("[SKIP] Optional application dependencies (--apps)")
    print("[SKIP] Live PostgreSQL/Gemini, real browser and deployment (manual only)")
    print(f"SUMMARY: PASS={passed} FAIL={failed} SKIP={1 if args.apps else 2}")
    return int(failed != 0)

if __name__ == "__main__":
    raise SystemExit(main())
