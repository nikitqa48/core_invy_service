from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal
from uuid import UUID

from domain.enums import ReceiptStatus


@dataclass
class ReceiptEntity:
    id: UUID
    org_id: UUID
    store_id: UUID
    stock_id: UUID
    supplier_id: UUID
    receipt_date: date
    invoice_number: str | None
    notes: str | None
    employee_id: UUID
    employee_name: str | None
    status: ReceiptStatus | None
    total_products: int | None
    total_amount: Decimal | None
    created_at: datetime
