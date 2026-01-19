from config.config import ALLOWED_EXTENSIONS, MAX_FILE_SIZE_MB

def get_file_extension(filename: str) -> str:
    return filename.split(".")[-1].lower()


def is_allowed_file(filename: str) -> bool:
    ext = get_file_extension(filename)
    return ext in ALLOWED_EXTENSIONS


def is_file_size_valid(uploaded_file) -> bool:
    # Streamlit uploaded_file has size in bytes
    max_bytes = MAX_FILE_SIZE_MB * 1024 * 1024
    return uploaded_file.size <= max_bytes


def validate_uploaded_file(uploaded_file):
    """
    Validates file extension and size.
    Raises ValueError if invalid.
    """
    if uploaded_file is None:
        raise ValueError("No file uploaded.")

    if not is_allowed_file(uploaded_file.name):
        raise ValueError
