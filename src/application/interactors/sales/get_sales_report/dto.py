from dataclasses import dataclass
from datetime import date
from decimal import Decimal
from uuid import UUID

from domain.entities.token import TokenPayload


@dataclass
class GetSalesReportCommand:
    token_payload: TokenPayload
    date_from: date
    date_to: date


@dataclass
class SalesReportSummaryDTO:
    revenue: Decimal
    profit: Decimal
    profit_calculated_for: int
    profit_total_products: int
    sales_count: int
    avg_check: Decimal


@dataclass
class SalesReportProductDTO:
    product_id: UUID
    product_name: str
    revenue: Decimal
    sold_count: Decimal
    was_in_stock: int
    current_stock: int


@dataclass
class SalesReportResultDTO:
    summary: SalesReportSummaryDTO
    products: list[SalesReportProductDTO]
