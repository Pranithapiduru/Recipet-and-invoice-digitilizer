import pytesseract
from PIL import Image

from config.config import TESSERACT_PATH
from ocr.image_preprocessing import preprocess_image
from ocr.pdf_processor import pdf_bytes_to_images

pytesseract.pytesseract.tesseract_cmd = TESSERACT_PATH


def extract_text(uploaded_file):
    file_ext = uploaded_file.name.split(".")[-1].lower()
    text = ""

    if file_ext == "pdf":
        pdf_bytes = uploaded_file.getvalue()  # ✅ SAFE
        images = pdf_bytes_to_images(pdf_bytes)

        for img in images:
            processed = preprocess_image(img)
            text += pytesseract.image_to_string(processed)

    else:
        image = Image.open(uploaded_file)
        processed = preprocess_image(image)
        text = pytesseract.image_to_string(processed)

    return text
