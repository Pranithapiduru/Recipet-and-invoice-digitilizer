from pdf2image import convert_from_bytes

# -------------------------------------------------
# POPPLER CONFIG (Windows)
# -------------------------------------------------
POPPLER_PATH = r"C:\Users\p.pranitha\Downloads\Release-25.12.0-0\poppler-25.12.0\Library\bin"


def pdf_bytes_to_images(pdf_bytes: bytes):
    """
    Convert raw PDF bytes into images.
    This is the CORRECT and SAFE method for Streamlit.
    """
    images = convert_from_bytes(
        pdf_bytes,
        dpi=300,
        poppler_path=POPPLER_PATH
    )
    return images


def pdf_to_images(uploaded_file):
    """
    BACKWARD-COMPATIBILITY WRAPPER.

    Allows old imports like:
        from ocr.pdf_processor import pdf_to_images

    Internally converts the file to bytes and
    calls the safe function.
    """
    pdf_bytes = uploaded_file.getvalue()
    return pdf_bytes_to_images(pdf_bytes)
