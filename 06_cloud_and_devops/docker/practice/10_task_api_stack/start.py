"""Compose adapter for the existing Phase 05 Task API.

Construct the SQLAlchemy URL safely (passwords may contain reserved
characters). Run migrations once before serving the single local API.
In a replicated deployment, use a separate migration job.
"""
import os
import subprocess
import sys

def database_url(environment):
    from sqlalchemy import URL
    return URL.create("postgresql+psycopg",
                      username=environment["POSTGRES_USER"],
                      password=environment["POSTGRES_PASSWORD"],
                      host="db", port=5432,
                      database=environment["POSTGRES_DB"]).render_as_string(hide_password=False)

def main():
    os.environ["MPYTHON_DATABASE_URL"] = database_url(os.environ)
    subprocess.run([sys.executable,"-m","alembic","upgrade","head"],check=True)
    os.execv(sys.executable,[sys.executable,"-m","uvicorn","app.main:from_env",
                             "--factory","--host","0.0.0.0","--port","8000"])

if __name__ == "__main__":
    main()
