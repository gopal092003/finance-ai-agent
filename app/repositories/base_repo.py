# app/repositories/base_repo.py

import json
import os
from typing import List, Dict, Any, Optional


class BaseRepository:
    """
    Simple file-based repository (JSON storage).
    Suitable for $0 budget projects.
    """

    def __init__(self, file_path: str):
        self.file_path = file_path
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        self._ensure_file()

    def _ensure_file(self) -> None:
        """Ensure file exists."""
        if not os.path.exists(self.file_path):
            with open(self.file_path, "w", encoding="utf-8") as f:
                json.dump([], f)

    def _read(self) -> List[Dict[str, Any]]:
        """Read all records."""
        with open(self.file_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _write(self, data: List[Dict[str, Any]]) -> None:
        """Write all records."""
        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def get_all(self) -> List[Dict[str, Any]]:
        return self._read()

    def get_by_id(self, record_id: str) -> Optional[Dict[str, Any]]:
        for item in self._read():
            if item.get("id") == record_id:
                return item
        return None

    def create(self, record: Dict[str, Any]) -> Dict[str, Any]:
        data = self._read()
        data.append(record)
        self._write(data)
        return record

    def update(self, record_id: str, updates: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        data = self._read()
        for i, item in enumerate(data):
            if item.get("id") == record_id:
                data[i] = {**item, **updates}
                self._write(data)
                return data[i]
        return None

    def delete(self, record_id: str) -> bool:
        data = self._read()
        new_data = [item for item in data if item.get("id") != record_id]
        if len(new_data) == len(data):
            return False
        self._write(new_data)
        return True