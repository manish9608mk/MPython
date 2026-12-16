# Phase 05 — Application Development

[Back to repository](../README.md) · [Backend learning map](../00_overview/06_apis_backend.ipynb) · [Streamlit map](../00_overview/11_streamlit.ipynb) · [AI map](../00_overview/10_ai_data.ipynb)

A gap-first reference library. Original Streamlit dashboards and Gemini chatbot are preserved. The new examples deepen missing application architecture, validation, state management and testing concepts. Repository coverage does not imply personal mastery.

## Topic index

| Area | Existing reference | New material |
| --- | --- | --- |
| FastAPI | [Original basic Docker GET](../06_cloud_and_devops/docker/practice/06_ports_mapping_fastapi/) | [FastAPI architecture and request lifecycle](fastapi/README.md), [Task API](fastapi/task_api/) |
| Backend contracts | [Phase 03 REST](../03_databases_and_apis/rest_api/) | Pydantic inputs/outputs, routers, middleware, exception handling, filtering and keyset pagination in Task API |
| Authentication and ownership | Earlier client-side authentication concepts | Argon2 password hashing, short-lived signed JWT, owner-scoped queries, invalid-token and cross-owner tests |
| ORM and migrations | [Phase 03 ORM](../03_databases_and_apis/sqlalchemy/) | SQLAlchemy session boundaries, Alembic initial migration and temporary SQLite integration tests |
| Streamlit | [Existing UI and dashboard projects](streamlit/) | [Multipage dashboard with forms, cache, session state and AppTest](streamlit/project/07_reference_dashboard/) |
| Gemini | [Original chatbot](gemini_ai/01_chatbot_using_gemini/) | [Structured output, bounded history, fake-provider tests and explicit opt-in adapter](gemini_ai/02_structured_response/) |

## Manual execution

Use separate virtual environments for Gemini, Streamlit and FastAPI.

Activate the relevant environment, inspect its requirements
and install the required dependencies before running the project.

Follow the individual project instructions:

- [FastAPI Task API](fastapi/task_api/README.md)
- [Streamlit](streamlit/)
- [Gemini AI](gemini_ai/)

Keep API keys and credentials private.

## Boundaries

- Read the project READMEs for manual local execution. The Task API is not production-ready. It has no token revocation/refresh, public deployment, distributed rate limiting or external identity provider.
- SQLite automated tests and local Docker PostgreSQL integration have passed.
- Streamlit tests simulate UI interaction, not real browser rendering.
- Gemini offline tests validate application logic, not model availability, SDK network behavior or output quality. Original model names remain unverified; new adapter requires explicit configuration and authorized live use.
- Eight Gemini offline tests passed. Eight Streamlit applications launched locally. Live AI responses and public deployment remain unverified. Legacy code has not received an exhaustive line-by-line audit.
