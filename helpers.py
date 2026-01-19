import re
from datetime import datetime

def clean_amount(text: str):
    """
    Extract numeric amount from OCR text.
    Example: 'Total: ₹1,234.50' -> 1234.50
    """
    if not text:
        return None

    match = re.search(r"(\d+[,\d]*\.?\d*)", text)
    if match:
        return float(match.group(1).replace(",", ""))
    return None


def clean_date(text: str):
    """
    Try to parse date from OCR text.
    Supports common formats.
    """
    if not text:
        return None

    possible_formats = [
        "%d/%m/%Y",
        "%d-%m-%Y",
        "%Y-%m-%d",
        "%d %b %Y",
        "%d %B %Y"
    ]

    for fmt in possible_formats:
        try:
            return datetime.strptime(text.strip(), fmt).date()
        except ValueError:
            continue

    return None


def normalize_text(text: str) -> str:
    """
    Cleans OCR text for easier parsing.
    """
    if not text:
        return ""

    text = text.replace("\n", " ")
    text = re.sub(r"\s+", " ", text)
    return text.strip()
