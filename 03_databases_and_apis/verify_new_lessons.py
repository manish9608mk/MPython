"""Verify Phase 03 additions without accessing external services."""
import argparse
from pathlib import Path
import sqlite3
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
OFFLINE = [
    "sql/02_query_patterns.py",
    "sqlite/theory/02_constraints_and_transactions.py",
    "sqlite/theory/03_indexes_and_query_plans.py",
    "sqlite/theory/04_schema_migrations.py",
    "rest_api/project/02_local_http_client.py",
    "rest_api/project/03_idempotency_and_rate_limit.py",
]
ORM = "sqlalchemy/01_models_and_sessions.py"
LIVE = [
    "postgresql/04_psycopg_connection.py",
    "postgresql/05_connection_pool.py",
    "mongodb/project/02_queries_indexes_aggregation.py",
]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--orm", action="store_true", help="also run SQLAlchemy with in-memory SQLite")
    args = parser.parse_args()
    if sys.version_info < (3,10) or sqlite3.sqlite_version_info < (3,25):
        raise SystemExit("Python 3.10+ and SQLite 3.25+ required")
    passed = failed = 0
    for lesson in OFFLINE + [ORM] + LIVE:
        try:
            path = ROOT / lesson
            compile(path.read_text(encoding="utf-8"), str(path), "exec")
        except (SyntaxError,OSError) as error:
            print(f"[FAIL] syntax {lesson}: {error}")
            failed += 1
    print("Syntax checked all ten new lab scripts.")
    for lesson in OFFLINE + ([ORM] if args.orm else []):
        try:
            result = subprocess.run([sys.executable,"-B",str(ROOT / lesson)],
                                    cwd=ROOT,capture_output=True,text=True,timeout=30)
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
    if not args.orm:
        print("[SKIP] SQLAlchemy (optional --orm)")
    print("[SKIP] PostgreSQL SQL/driver/pool and MongoDB live labs (explicit manual setup)")
    print(f"SUMMARY: PASS={passed} FAIL={failed} SKIP={1 if args.orm else 2}")
    return int(failed != 0)

if __name__ == "__main__":
    raise SystemExit(main())
