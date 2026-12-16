"""Bounded conversation history with atomic turn recording.

This provider-independent model does not claim token-exact budgeting.
History includes only completed successful turns. A failed call must
not duplicate a user message or silently switch models.
"""
from dataclasses import dataclass, field

@dataclass
class Conversation:
    max_turns: int = 5
    turns: list[tuple[str,str]] = field(default_factory=list)

    def send(self, text, provider):
        text = text.strip()
        if not text or len(text)>1000 or not 1<=self.max_turns<=20:
            raise ValueError("Invalid message or history limit")
        history = tuple(self.turns[-self.max_turns:])
        answer = provider(history,text)
        if not isinstance(answer,str) or not answer.strip() or len(answer)>4000:
            raise ValueError("Missing or oversized reply")
        self.turns = (self.turns + [(text,answer.strip())])[-self.max_turns:]
        return answer.strip()

    def clear(self):
        self.turns.clear()
