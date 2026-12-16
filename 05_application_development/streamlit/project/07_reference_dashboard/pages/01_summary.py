"""Second page: shares session state, caches pure summary calculations."""
from collections import Counter
import streamlit as st

st.title("Category summary")

@st.cache_data(ttl=60, max_entries=32)
def summarize(categories):
    return dict(sorted(Counter(categories).items()))

records = st.session_state.get("tasks", [])
# Only non-sensitive category labels enter the shared data cache.
counts = summarize(tuple(item["category"] for item in records))
st.metric("Tasks", len(records))
if counts:
    st.bar_chart(counts)
else:
    st.info("Add tasks on the main page first.")
st.page_link("app.py", label="Back to tasks")
