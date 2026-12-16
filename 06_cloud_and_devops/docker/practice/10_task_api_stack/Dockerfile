# Build context: repository root. Local reference, not a production image.
FROM python:3.12-slim AS builder
ENV PIP_DISABLE_PIP_VERSION_CHECK=1
RUN python -m venv /opt/venv
COPY 06_cloud_and_devops/docker/practice/10_task_api_stack/requirements.txt /tmp/requirements.txt
RUN /opt/venv/bin/pip install --no-cache-dir -r /tmp/requirements.txt

FROM python:3.12-slim AS runtime
ENV PATH="/opt/venv/bin:$PATH" PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
RUN groupadd --gid 10001 app && useradd --uid 10001 --gid 10001 --no-create-home app
WORKDIR /app
COPY --from=builder /opt/venv /opt/venv
COPY 05_application_development/fastapi/task_api/app /app/app
COPY 05_application_development/fastapi/task_api/migrations /app/migrations
COPY 05_application_development/fastapi/task_api/alembic.ini /app/alembic.ini
COPY 06_cloud_and_devops/docker/practice/10_task_api_stack/start.py /app/start.py
USER 10001:10001
EXPOSE 8000
CMD ["python", "start.py"]
