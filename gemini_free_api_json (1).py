# Free-tier LLM API + JSON parsing
# Student: Nosheen Noor
# Date: 31-12-2026
#
# Uses the Google Gemini Developer API (AI Studio).
# Free-tier access depends on your account, project, model, and quota.
#
# SETUP IN VS CODE (PowerShell):
#   python -m pip install --upgrade google-genai
#   $env:GEMINI_API_KEY="YOUR_GEMINI_API_KEY"
#   python gemini_free_api_json.py
#
# Get a Gemini API key: https://aistudio.google.com/app/apikey
# Check free-tier model availability and quotas in Google AI Studio.
# Never paste your API key into this file or upload it to GitHub.

import json
import os
from google import genai

MODEL = "gemini-3.5-flash-lite"


def main():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("GEMINI_API_KEY is not set.")
        print('In PowerShell, run: $env:GEMINI_API_KEY="your-gemini-api-key"')
        return

    client = genai.Client(api_key=api_key)

    # TASK 1: Call an LLM API and print the reply.
    print("\n--- TASK 1: LLM API reply ---")
    reply = client.interactions.create(
        model=MODEL,
        input="Explain what a Large Language Model (LLM) is in three simple sentences.",
        store=False,
    )
    print(reply.output_text)

    # TASK 2: Request structured JSON and parse it in Python.
    print("\n--- TASK 2: JSON output and parsing ---")
    json_reply = client.interactions.create(
        model=MODEL,
        input=(
            "Return a JSON object about learning Python. "
            "Include exactly these fields: topic (string), "
            "difficulty (string), and one_tip (string)."
        ),
        response_format={
            "type": "text",
            "mime_type": "application/json",
            "schema": {
                "type": "object",
                "properties": {
                    "topic": {"type": "string"},
                    "difficulty": {"type": "string"},
                    "one_tip": {"type": "string"},
                },
                "required": ["topic", "difficulty", "one_tip"],
            },
        },
        store=False,
    )

    raw_json = json_reply.output_text
    print("Raw JSON from Gemini:")
    print(raw_json)

    data = json.loads(raw_json)
    print("\nParsed JSON values:")
    print("Topic:", data["topic"])
    print("Difficulty:", data["difficulty"])
    print("One tip:", data["one_tip"])


if __name__ == "__main__":
    main()
