from dataclasses import dataclass
from datetime import date
from decimal import Decimal
from uuid import UUID


@dataclass
class CreateReceiptQuery:
    org_id: UUID
    store_id: UUID
    stock_id: UUID
    supplier_id: UUID
    receipt_date: date
    employee_id: UUID
    employee_name: str
    total_products: int
    total_amount: Decimal
    invoice_number: str | None = None
    notes: str | None = None
    status: str = "COMPLETED"
