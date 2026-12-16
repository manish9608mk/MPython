# Streamlit multipage reference

From this directory, in the Phase 05 environment:

    python -m streamlit run app.py --server.address 127.0.0.1
    python -m pytest -q test_dashboard.py

The main page batches widget values in a form. A second file-based page reads the same session records and demonstrates a bounded pure-function cache. AppTest simulates script reruns, widget input and page switching; it does not replace real browser, deployment or visual accessibility testing.

Streamlit reruns scripts when widgets change; forms batch changes until submit. Session state belongs to a browser session and is not durable persistence. cache_data is for serializable results and can be shared between sessions; cache_resource is for shared resources that must be safe for concurrent access. Never put credentials or private per-user records in shared caches. Use explicit invalidation/TTL where data changes. Avoid long blocking work on every rerun. Keep pure business logic separate from UI.

This demo has no login. Real authentication needs an approved identity system and server-side authorization; hiding a widget is not authorization. A deployed app should manage secrets outside tracked files, use HTTPS and resource limits. The existing dashboard examples remain unchanged. See https://docs.streamlit.io/develop/concepts/app-testing/ for test details.
