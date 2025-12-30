import easyocr
import cv2
import numpy as np
import re
from pdf2image import convert_from_path
import tempfile
import pdfplumber


# Initialize EasyOCR reader (multi-language)
reader = easyocr.Reader(['en', 'hi'], gpu=False)


def preprocess_image(image_path):
    """
    Improve image quality for OCR:
    - Read image safely
    - Convert to grayscale
    - Resize (improves OCR accuracy)
    - Noise removal
    - Adaptive thresholding
    """
    img = cv2.imread(image_path)
    if img is None:
        raise FileNotFoundError(f"Unable to read image: {image_path}")

    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Resize (important for OCR accuracy)
    gray = cv2.resize(
        gray, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC
    )

    # Remove noise
    gray = cv2.GaussianBlur(gray, (5, 5), 0)

    # Adaptive thresholding (better than Otsu for OCR)
    thresh = cv2.adaptiveThreshold(
        gray,
        255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        31,
        2
    )

    return thresh



def clean_text(text):
    """
    Clean OCR output while preserving
    English + Hindi characters
    """
    text = re.sub(r'[^A-Za-z0-9\u0900-\u097F:/.\- ]', ' ', text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

def extract_text_from_pdf(pdf_path):
    pages = convert_from_path(pdf_path)

    extracted_text = []
    confidences = []

    for page in pages:
        image_np = np.array(page)
        results = reader.readtext(image_np)

        for (_, text, confidence) in results:
            extracted_text.append(text)
            confidences.append(confidence)

    raw_text = " ".join(extracted_text)
    cleaned_text = clean_text(raw_text)

    avg_confidence = (
        float(sum(confidences) / len(confidences))
        if confidences else 0.0
    )

    return cleaned_text, round(avg_confidence, 2)

def extract_text_from_pdf_text_layer(pdf_path):
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + " "
    return clean_text(text)

def extract_text(image_path: str):
    """
    Extract text from image or PDF.
    1. PDF → text layer extraction
    2. PDF → OCR fallback
    3. Image → OCR
    """
    try:
        extracted_text = []
        confidences = []

        # 🔹 PDF handling
        if image_path.lower().endswith(".pdf"):

            # 1️⃣ Try TEXT-BASED PDF extraction
            text = extract_text_from_pdf_text_layer(image_path)
            if text.strip():
                return {
                    "text": text,
                    "confidence": 0.9,
                    "warning": None
                }

            # 2️⃣ OCR fallback (SCANNED PDF)
            pages = convert_from_path(image_path)
            for page in pages:
                image_np = np.array(page)
                results = reader.readtext(image_np)
                for (_, t, c) in results:
                    extracted_text.append(t)
                    confidences.append(c)

        # 🔹 IMAGE handling
        else:
            image_np = preprocess_image(image_path)
            results = reader.readtext(image_np)
            for (_, t, c) in results:
                extracted_text.append(t)
                confidences.append(c)

        raw_text = " ".join(extracted_text)
        cleaned_text = clean_text(raw_text)

        avg_confidence = (
            float(sum(confidences) / len(confidences))
            if confidences else 0.0
        )

        return {
            "text": cleaned_text,
            "confidence": round(avg_confidence, 2),
            "warning": "Low OCR confidence" if avg_confidence < 0.5 else None
        }

    except Exception as e:
        return {
            "text": "",
            "confidence": 0.0,
            "warning": "OCR failed",
            "error": str(e)
        }


