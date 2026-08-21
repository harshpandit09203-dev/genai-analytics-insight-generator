import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()

MODEL = "gemini-3.6-flash"
API_URL = (
    "https://generativelanguage.googleapis.com/v1beta/models/"
    f"{MODEL}:generateContent"
)


def generate_ai_report(payload):

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError(
            "GEMINI_API_KEY is not configured. "
            "Check your .env file."
        )

    prompt = f"""
You are a senior business data analyst.

Analyze the following structured e-commerce KPI data.

IMPORTANT RULES:
- Do not calculate new metrics.
- Use only the provided analytical results.
- Do not invent facts or numbers.
- Focus on business interpretation.
- Keep the report concise and management-ready.

Create the report using exactly these sections:

1. Executive Summary
2. Key Insights
3. Risks / Anomalies
4. Business Implications
5. Recommended Actions

Structured KPI data:

{json.dumps(payload, indent=2)}
"""

    request_body = {
        "contents": [
            {
                "parts": [
                    {
                        "text": prompt
                    }
                ]
            }
        ]
    }

    params = {
        "key": api_key
    }

    print("\n===== GEMINI REQUEST =====")
    print("Model:", MODEL)

    response = requests.post(
        API_URL,
        params=params,
        json=request_body,
        timeout=60
    )

    print("\n===== GEMINI RESPONSE =====")
    print("STATUS:", response.status_code)

    if response.status_code != 200:
        print("ERROR:", response.text)

    response.raise_for_status()

    result = response.json()

    try:
        return result["candidates"][0]["content"]["parts"][0]["text"]
    except (KeyError, IndexError):
        return result