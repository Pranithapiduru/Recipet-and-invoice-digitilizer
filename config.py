import os

# =========================================================
# APPLICATION CONFIGURATION
# =========================================================

APP_TITLE = "Receipt Vault & Analyzer"

# =========================================================
# BASE DIRECTORY
# =========================================================

# Project root directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# =========================================================
# DATABASE CONFIGURATION (SQLite)
# =========================================================

DATA_DIR = os.path.join(BASE_DIR, "data")
DB_PATH = os.path.join(DATA_DIR, "receipts.db")

# Ensure data directory exists
os.makedirs(DATA_DIR, exist_ok=True)

# =========================================================
# OCR CONFIGURATION (TESSERACT)
# =========================================================

# Default Windows installation path
TESSERACT_PATH = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# =========================================================
# FILE UPLOAD CONFIGURATION
# =========================================================

# Allowed receipt formats
ALLOWED_EXTENSIONS = ["png", "jpg", "jpeg", "pdf"]

# Maximum upload size (in MB)
MAX_FILE_SIZE_MB = 10

# =========================================================
# IMAGE PROCESSING CONFIGURATION
# =========================================================

IMAGE_DPI = 300
GRAYSCALE = True

# =========================================================
# ANALYTICS CONFIGURATION
# =========================================================

CURRENCY_SYMBOL = "₹"

# =========================================================
# ENVIRONMENT CHECK HELPERS (OPTIONAL)
# =========================================================

def is_windows():
    return os.name == "nt"

# ----------------------------------------
# GEMINI AI CONFIGURATION
# ----------------------------------------

GEMINI_API_KEY = "AIzaSyB5haaVB5Vchw2buKeVDkT8l9bAbPs3AHY"

