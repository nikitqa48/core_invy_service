from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal
from uuid import UUID

from domain.entities.token import TokenPayload


@dataclass
class GetReceiptsListCommand:
    token_payload: TokenPayload
    store_id: UUID | None = None
    supplier_id: UUID | None = None
    status: str | None = None
    date_from: date | None = None
    date_to: date | None = None
    limit: int = 20
    offset: int = 0


@dataclass
class ReceiptsListItemDTO:
    id: UUID
    supplier_id: UUID
    employee_id: UUID
    employee_name: str
    status: str
    total_products: int
    total_amount: Decimal
    receipt_date: date
    created_at: datetime


@dataclass
class ReceiptsListGroupDTO:
    date: date
    receipts: list[ReceiptsListItemDTO]


@dataclass
class ReceiptsListResultDTO:
    groups: list[ReceiptsListGroupDTO]
    total: int
