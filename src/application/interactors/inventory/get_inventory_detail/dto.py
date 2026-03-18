from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal
from uuid import UUID

from domain.entities.token import TokenPayload


@dataclass
class GetInventoryDetailCommand:
    inventory_id: UUID
    token_payload: TokenPayload


@dataclass
class InventoryDetailProductDTO:
    id: UUID
    product_id: UUID
    product_name: str
    expected_quantity: int
    actual_quantity: int
    difference: int


@dataclass
class InventoryDetailDTO:
    id: UUID
    org_id: UUID
    store_id: UUID
    stock_id: UUID
    employee_id: UUID
    inventory_date: date
    notes: str | None
    status: str | None
    total_checked: int | None
    total_matched: int | None
    total_discrepancy: int | None
    shortage_amount: Decimal | None
    surplus_amount: Decimal | None
    created_at: datetime
    products: list[InventoryDetailProductDTO]
