"""Simulated Streamlit runs; no external server or real browser."""
from pathlib import Path
from streamlit.testing.v1 import AppTest

APP = Path(__file__).with_name("app.py")
# Allow cold imports (pandas/Arrow) on slower local and CI runners.
# Keep a finite timeout and retain every behavior assertion.
RUN_TIMEOUT = 15

def test_form_and_navigation():
    at = AppTest.from_file(str(APP), default_timeout=RUN_TIMEOUT).run()
    assert not at.exception
    assert at.metric[0].value == "0"
    at.text_input[0].set_value("Review SQL")
    at.selectbox[0].set_value("Study")
    at.button[0].click().run()
    assert not at.exception
    assert at.metric[0].value == "1"
    assert at.session_state["tasks"] == [{"title":"Review SQL","category":"Study"}]
    at.switch_page("pages/01_summary.py").run()
    assert not at.exception
    assert at.metric[0].value == "1"

def test_empty_and_clear():
    at = AppTest.from_file(str(APP), default_timeout=RUN_TIMEOUT).run()
    at.button[0].click().run()
    assert not at.exception and len(at.error) == 1
    at.text_input[0].set_value("Example")
    at.button[0].click().run()
    assert at.metric[0].value == "1"
    at.button[1].click().run()
    assert not at.exception and at.metric[0].value == "0"
