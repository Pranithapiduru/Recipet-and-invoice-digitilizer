import json
from ai.gemini_client import ask_gemini


def extract_receipt_fields_ai(ocr_text: str) -> dict:
    """
    Use Gemini to intelligently extract receipt fields.
    """
    prompt = f"""
    You are given OCR text from a receipt.

    Extract:
    - merchant
    - date (YYYY-MM-DD if possible)
    - total_amount (number only)

    Return ONLY valid JSON.

    OCR TEXT:
    {ocr_text}
    """

    response = ask_gemini(prompt)

    try:
        return json.loads(response)
    except Exception:
        return {
            "merchant": None,
            "date": None,
            "total_amount": None
        }
