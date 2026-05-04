# app/parsers/pdf/ocr_parser.py

from typing import List, Dict, Any

import fitz  # PyMuPDF
import pytesseract
from PIL import Image

from app.parsers.base_parser import BaseParser
from app.parsers.utils import validate_file_exists, clean_text


class OCRParser(BaseParser):
    """OCR parser for scanned PDFs."""

    def parse(self, file_path: str) -> List[Dict[str, Any]]:
        if not validate_file_exists(file_path):
            return []

        records: List[Dict[str, Any]] = []

        try:
            doc = fitz.open(file_path)

            for page_num in range(len(doc)):
                page = doc.load_page(page_num)
                pix = page.get_pixmap()

                image = Image.frombytes(
                    "RGB",
                    [pix.width, pix.height],
                    pix.samples,
                )

                text = pytesseract.image_to_string(image)
                text = clean_text(text)

                if text:
                    records.append(
                        {
                            "page": page_num + 1,
                            "text": text,
                        }
                    )

        except Exception:
            return []

        return records