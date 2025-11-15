# src/extractor.py
from pdfminer.high_level import extract_text as pdf_extract
import docx2txt
from PIL import Image
import pytesseract
import io

def extract_from_pdf(path):
    try:
        return pdf_extract(path)
    except Exception:
        return ""

def extract_from_docx(path):
    return docx2txt.process(path)

def extract_with_ocr(path):
    # simple single-page OCR fallback
    image = Image.open(path)
    return pytesseract.image_to_string(image)

def extract_text(path):
    ext = path.lower()

    if ext.endswith('.pdf'):
        text = extract_from_pdf(path)
        return text if len(text.strip()) > 50 else extract_with_ocr(path)

    if ext.endswith('.docx'):
        return extract_from_docx(path)

    if ext.endswith(('.png', '.jpg', '.jpeg')):
        return extract_with_ocr(path)

    return "Unsupported file format."



