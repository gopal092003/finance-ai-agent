# app/repositories/transaction_repo.py

from typing import List, Dict, Any
import os

from app.repositories.base_repo import BaseRepository
from app.config import get_settings


class TransactionRepository(BaseRepository):
    def __init__(self):
        settings = get_settings()
        file_path = os.path.join(settings.PROCESSED_DATA_PATH, "transactions.json")
        super().__init__(file_path)

    def get_by_type(self, txn_type: str) -> List[Dict[str, Any]]:
        return [txn for txn in self.get_all() if txn.get("type") == txn_type]

    def get_total_by_type(self, txn_type: str) -> float:
        return sum(
            float(txn.get("amount", 0))
            for txn in self.get_by_type(txn_type)
        )