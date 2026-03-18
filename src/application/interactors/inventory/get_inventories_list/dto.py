from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal
from uuid import UUID

from domain.entities.token import TokenPayload
from domain.enums import InventoryStatus


@dataclass
class GetInventoriesListCommand:
    token_payload: TokenPayload
    store_id: UUID | None = None
    status: str | None = None
    date_from: date | None = None
    date_to: date | None = None
    limit: int = 20
    offset: int = 0


@dataclass
class InventoriesListItemDTO:
    id: UUID
    stock_id: UUID
    employee_id: UUID
    inventory_date: date
    status: str
    total_checked: int
    total_matched: int
    total_discrepancy: int
    shortage_amount: Decimal
    surplus_amount: Decimal
    created_at: datetime


@dataclass
class InventoriesListGroupDTO:
    date: date
    inventories: list[InventoriesListItemDTO]


@dataclass
class InventoriesListResultDTO:
    groups: list[InventoriesListGroupDTO]
    total: int
