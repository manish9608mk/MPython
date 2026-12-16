"""Deterministic provider-independent AI tests."""
import pytest
from structured import summarize, ModelResponseError
from conversation import Conversation

def test_valid_schema():
    def fake(prompt,schema):
        assert "tuples" in prompt and "points" in schema["properties"]
        return '{"topic":"tuples","points":["Fixed sequence"],"confidence":"high"}'
    assert summarize("tuples",fake).points == ["Fixed sequence"]

@pytest.mark.parametrize("raw",["","not json",
    '{"topic":"x","points":[],"confidence":"high"}',
    '{"topic":"x","points":["a"],"confidence":"unknown"}',
    '{"topic":"x","points":[" "],"confidence":"low"}',
    '{"topic":"x","points":["a"],"confidence":"low","extra":1}'])
def test_invalid_output(raw):
    with pytest.raises(ModelResponseError):
        summarize("topic",lambda p,s:raw)

def test_bounded_history_and_failure():
    chat = Conversation(max_turns=2)
    for i in range(3):
        chat.send(str(i),lambda history,text:"reply "+text)
    assert chat.turns == [("1","reply 1"),("2","reply 2")]
    previous = chat.turns.copy()
    with pytest.raises(ValueError):
        chat.send("next",lambda h,t:"")
    assert chat.turns == previous
    chat.clear()
    assert not chat.turns
