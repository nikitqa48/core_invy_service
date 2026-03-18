from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal
from uuid import UUID

from domain.entities.token import TokenPayload


@dataclass
class GetReturnsListCommand:
    token_payload: TokenPayload
    store_id: UUID | None = None
    employee_id: UUID | None = None
    date_from: date | None = None
    date_to: date | None = None
    limit: int = 20
    offset: int = 0


@dataclass
class ReturnsListItemDTO:
    id: UUID
    sale_id: UUID
    employee_id: UUID
    refund_method: str
    total_amount: Decimal
    created_at: datetime


@dataclass
class ReturnsListGroupDTO:
    date: date
    returns: list[ReturnsListItemDTO]


@dataclass
class ReturnsListResultDTO:
    groups: list[ReturnsListGroupDTO]
    total: int
