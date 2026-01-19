import os
from google import genai


def ask_gemini(prompt: str) -> str:
    """
    Dynamically create Gemini client using API key
    provided from sidebar or environment.
    """
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise RuntimeError("Gemini API key not provided")

    client = genai.Client(api_key=api_key)

    response = client.models.generate_content(
        model="gemini-1.0-pro",
        contents=prompt
    )

    return response.text.strip()
