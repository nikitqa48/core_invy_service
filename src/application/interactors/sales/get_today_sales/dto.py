from dataclasses import dataclass
from decimal import Decimal
from uuid import UUID

from domain.entities.token import TokenPayload


@dataclass
class GetTodaySalesCommand:
    token_payload: TokenPayload


@dataclass
class TodaySaleItemDTO:
    id: UUID
    employee_id: UUID
    employee_name: str
    payment_method: str
    total_amount: Decimal
    total_discount: Decimal
    status: str


@dataclass
class TodaySalesResultDTO:
    revenue: Decimal
    revenue_yesterday: Decimal
    revenue_change_percent: Decimal
    sales_count: int
    average_check: Decimal
    returns_amount: Decimal
    sales: list[TodaySaleItemDTO]
