# app/parsers/utils.py

import os
from typing import List


def validate_file_exists(file_path: str) -> bool:
    return os.path.exists(file_path)


def get_file_extension(file_path: str) -> str:
    return os.path.splitext(file_path)[1].lower().replace(".", "")


def clean_text(text: str) -> str:
    if not text:
        return ""
    return " ".join(text.split())


def split_lines(text: str) -> List[str]:
    return [line.strip() for line in text.splitlines() if line.strip()]