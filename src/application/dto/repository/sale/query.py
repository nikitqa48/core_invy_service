from dataclasses import dataclass
from decimal import Decimal
from uuid import UUID


@dataclass
class CreateSaleQuery:
    org_id: UUID
    store_id: UUID
    employee_id: UUID
    employee_name: str
    payment_method: str
    total_amount: Decimal
    total_discount: Decimal
    status: str = "COMPLETED"
    notes: str | None = None
