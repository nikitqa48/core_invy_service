from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal
from uuid import UUID

from domain.entities.token import TokenPayload


@dataclass
class GetSalesListCommand:
    token_payload: TokenPayload
    store_id: UUID | None = None
    employee_id: UUID | None = None
    payment_method: str | None = None
    status: str | None = None
    date_from: date | None = None
    date_to: date | None = None
    limit: int = 20
    offset: int = 0


@dataclass
class SalesListItemDTO:
    id: UUID
    employee_id: UUID
    employee_name: str
    status: str
    payment_method: str
    total_amount: Decimal
    total_discount: Decimal
    created_at: datetime


@dataclass
class SalesListGroupDTO:
    date: date
    sales: list[SalesListItemDTO]


@dataclass
class SalesListResultDTO:
    groups: list[SalesListGroupDTO]
    total: int
