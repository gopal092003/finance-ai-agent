# app/parsers/pdf/__init__.py

from .pdf_parser import PDFParser
from .ocr_parser import OCRParser

__all__ = [
    "PDFParser",
    "OCRParser",
]