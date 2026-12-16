# Gemini application reference: structured output and conversation boundaries

The original chatbot remains a learning prototype. Its model names and fallback assumptions are not verified live; the configured model should be checked against the provider's current available models. In this newer reference, no model name or API key is hardcoded. The SDK adapter is explicit opt-in and has no automatic fallback.

## Concepts

- Request a response schema and independently validate returned data with Pydantic. Schema validity does not ensure truth or relevance.
- Separate provider calls from parsing and application behavior. Inject a fake provider for deterministic tests.
- Treat model output and retrieved text as untrusted. Do not execute output as code, SQL or privileged actions. Validate the requested operation and require appropriate authorization.
- Keep a bounded conversation history. Token-based limits, summaries and provider-specific context windows require further design; this lab uses character/turn bounds only.
- Handle missing/blocked/invalid responses and SDK errors distinctly. Retry transient failures only with bounded policy and awareness of costs; do not silently retry authentication failures or switch to unrelated models.
- Never log keys, private messages or full provider error payloads. Keep credentials out of source control. Do not send personal data without a legitimate, authorized purpose.

## Verification

Use the existing chatbot virtual environment:

    ../01_chatbot_using_gemini/.venv/bin/python -m pytest -q test_reference.py

All eight offline tests passed locally.

No external calls or credentials required. The live_example.py adapter is deliberately excluded. Only run it in an authorized environment with explicit permission, an available compatible model, and understood quota/privacy terms. See https://ai.google.dev/gemini-api/docs/structured-output and https://ai.google.dev/gemini-api/docs/models for current provider guidance. The live SDK path and actual response quality are not verified by offline tests.
