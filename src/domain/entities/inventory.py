from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal
from uuid import UUID

from domain.enums import InventoryStatus


@dataclass
class InventoryEntity:
    id: UUID
    org_id: UUID
    store_id: UUID
    stock_id: UUID
    employee_id: UUID
    inventory_date: date
    notes: str | None
    total_checked: int | None
    total_matched: int | None
    total_discrepancy: int | None
    shortage_amount: Decimal | None
    surplus_amount: Decimal | None
    status: InventoryStatus | None
    is_active: bool
    created_at: datetime
    updated_at: datetime
