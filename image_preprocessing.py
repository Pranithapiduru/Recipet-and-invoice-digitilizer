import cv2
import numpy as np
from PIL import Image

def preprocess_image(pil_image: Image.Image) -> Image.Image:
    """
    Resize + denoise + binarize (Milestone-1 requirement)
    """
    img = np.array(pil_image)

    # Resize
    img = cv2.resize(img, None, fx=1.5, fy=1.5, interpolation=cv2.INTER_CUBIC)

    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Denoise
    denoised = cv2.fastNlMeansDenoising(gray, h=30)

    # Binarize
    _, binary = cv2.threshold(
        denoised, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )

    return Image.fromarray(binary)
