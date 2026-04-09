import json
import requests
from floom import app, context


@app.action
def summarize(text: str) -> dict:
    """Summarize text using the Gemini API."""
    api_key = context.get_secret("GEMINI_API_KEY")
    resp = requests.post(
        f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={api_key}",
        headers={"Content-Type": "application/json"},
        json={
            "contents": [
                {"parts": [{"text": f"Summarize the following text in 2-3 sentences:\n\n{text}"}]}
            ]
        },
    )
    data = resp.json()
    summary = data["candidates"][0]["content"]["parts"][0]["text"]
    return {"summary": summary}
