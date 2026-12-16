"""Multipage Streamlit example: form submission and session-local records."""
import streamlit as st

st.set_page_config(page_title="Task Dashboard", layout="wide")
st.title("Task Dashboard")
st.caption("Synthetic, session-local learning records. No real account or database.")
if "tasks" not in st.session_state:
    st.session_state.tasks = []
with st.form("new_task", clear_on_submit=True):
    title = st.text_input("Task title", max_chars=120)
    category = st.selectbox("Category", ["Study", "Project", "Other"])
    submitted = st.form_submit_button("Add task")
if submitted:
    if not title.strip():
        st.error("Enter a nonempty title.")
    elif len(st.session_state.tasks) >= 100:
        st.error("Session limit reached.")
    else:
        st.session_state.tasks.append({"title":title.strip(),"category":category})
        st.success("Task added")
st.metric("Tasks", len(st.session_state.tasks))
if st.button("Clear session records"):
    st.session_state.tasks = []
    st.rerun()
st.dataframe(st.session_state.tasks)
st.page_link("pages/01_summary.py", label="Open summary")
