# app/parsers/csv/csv_parser.py

from typing import List, Dict, Any

import pandas as pd

from app.parsers.base_parser import BaseParser
from app.parsers.utils import validate_file_exists


class CSVParser(BaseParser):
    """CSV parser using pandas."""

    def parse(self, file_path: str) -> List[Dict[str, Any]]:
        if not validate_file_exists(file_path):
            return []

        try:
            df = pd.read_csv(file_path)
            return df.to_dict(orient="records")
        except Exception:
            return []