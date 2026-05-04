# app/repositories/invoice_repo.py

from typing import List, Dict, Any
import os

from app.repositories.base_repo import BaseRepository
from app.config import get_settings


class InvoiceRepository(BaseRepository):
    def __init__(self):
        settings = get_settings()
        file_path = os.path.join(settings.PROCESSED_DATA_PATH, "invoices.json")
        super().__init__(file_path)

    def get_overdue_invoices(self) -> List[Dict[str, Any]]:
        return [inv for inv in self.get_all() if inv.get("status") == "overdue"]

    def get_unpaid_invoices(self) -> List[Dict[str, Any]]:
        return [inv for inv in self.get_all() if inv.get("status") in ["unpaid", "overdue"]]