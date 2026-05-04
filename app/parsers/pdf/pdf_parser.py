# app/parsers/pdf/pdf_parser.py

from typing import List, Dict, Any

import pdfplumber

from app.parsers.base_parser import BaseParser
from app.parsers.utils import validate_file_exists, clean_text


class PDFParser(BaseParser):
    """PDF parser using pdfplumber."""

    def parse(self, file_path: str) -> List[Dict[str, Any]]:
        if not validate_file_exists(file_path):
            return []

        records: List[Dict[str, Any]] = []

        try:
            with pdfplumber.open(file_path) as pdf:
                for page_num, page in enumerate(pdf.pages):
                    text = page.extract_text() or ""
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