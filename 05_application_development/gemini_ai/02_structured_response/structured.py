"""Structured model output: provider boundary and local schema validation.

Default tests use a fake provider; they never send network requests.
Model output is untrusted data even when the provider requests a schema.
A valid schema is not proof of factual correctness.
"""
from collections.abc import Callable
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field, ValidationError

class StudySummary(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    topic: str = Field(min_length=1,max_length=80)
    points: list[str] = Field(min_length=1,max_length=5)
    confidence: Literal["low","medium","high"]

class ModelResponseError(ValueError):
    pass

def summarize(topic: str, provider: Callable[[str,dict],str]) -> StudySummary:
    topic = topic.strip()
    if not 1 <= len(topic) <= 80:
        raise ValueError("Topic must contain 1–80 characters")
    prompt = "Provide a short educational summary of this topic: " + topic
    raw = provider(prompt, StudySummary.model_json_schema())
    if not isinstance(raw,str) or not raw.strip() or len(raw)>16000:
        raise ModelResponseError("Missing or oversized model response")
    try:
        result = StudySummary.model_validate_json(raw)
    except ValidationError:
        raise ModelResponseError("Model response did not match the expected schema") from None
    if any(not p.strip() or len(p)>300 for p in result.points):
        raise ModelResponseError("Invalid point length")
    return result
