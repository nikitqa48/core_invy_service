from dataclasses import dataclass
from datetime import date
from uuid import UUID


@dataclass
class CreateInventoryQuery:
    org_id: UUID
    store_id: UUID
    stock_id: UUID
    employee_id: UUID
    inventory_date: date
    status: str = "COMPLETED"
    notes: str | None = None
