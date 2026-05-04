# app/parsers/base_parser.py

from abc import ABC, abstractmethod
from typing import List, Dict, Any


class BaseParser(ABC):
    """Abstract base parser."""

    @abstractmethod
    def parse(self, file_path: str) -> List[Dict[str, Any]]:
        """Parse file and return structured records."""
        raise NotImplementedError