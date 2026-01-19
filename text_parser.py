import re
from utils.helpers import normalize_text, clean_amount


def extract_merchant(text: str) -> str:
    lines = text.split("\n")
    for line in lines:
        line = line.strip()
        if len(line) > 3:
            return line.upper()
    return "UNKNOWN"


def extract_total_amount(text: str):
    text = normalize_text(text)

    patterns = [
        r"total\s*[:\-]?\s*₹?\s*(\d+[,\d]*\.?\d*)",
        r"amount\s*[:\-]?\s*₹?\s*(\d+[,\d]*\.?\d*)"
    ]

    for pattern in patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            return float(match.group(1).replace(",", ""))

    return clean_amount(text)
def extract_items(text: str):
    """
    Extract item-wise details from OCR text.
    Expected format (flexible):
    ITEM_NAME   QTY   PRICE
    """
    items = []
    lines = text.split("\n")

    for line in lines:
        line = line.strip()
        if len(line) < 5:
            continue

        # Example matches: ITEM 1  2  45.00
        match = re.search(
            r"([A-Za-z ].+?)\s+(\d+)\s+(\d+[.,]?\d*)",
            line
        )

        if match:
            name = match.group(1).strip()
            qty = int(match.group(2))
            price = float(match.group(3).replace(",", ""))

            items.append({
                "name": name,
                "quantity": qty,
                "price": price
            })

    return items
