"""Explicit opt-in Gemini structured output; no calls during imports/tests."""
import os
from structured import summarize

def main():
    if os.environ.get("MPYTHON_ENABLE_LIVE_AI") != "1":
        raise SystemExit("Live AI disabled; review provider terms, privacy and possible charges first.")
    key = os.environ.get("GEMINI_API_KEY")
    model = os.environ.get("GEMINI_MODEL")
    if not key or not model:
        raise SystemExit("Configure an authorized API key and supported model explicitly.")
    from google import genai
    from google.genai import types
    # One synthetic topic, no private records; no automatic retry or fallback.
    with genai.Client(api_key=key, http_options=types.HttpOptions(timeout=30000)) as client:
        def provider(prompt,schema):
            # JSON Schema support varies by model; validate locally afterward.
            response = client.models.generate_content(
                model=model, contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_json_schema=schema,
                    max_output_tokens=512,
                ),
            )
            return response.text or ""
        result = summarize("Python tuples",provider)
        print(result.model_dump_json(indent=2))

if __name__ == "__main__":
    main()
