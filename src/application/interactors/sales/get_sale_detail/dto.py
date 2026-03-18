from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from uuid import UUID

from domain.entities.token import TokenPayload


@dataclass
class GetSaleDetailCommand:
    sale_id: UUID
    token_payload: TokenPayload


@dataclass
class SaleDetailProductDTO:
    id: UUID
    product_id: UUID
    product_name: str
    sale_type: str | None
    quantity: Decimal
    unit_price: Decimal
    discount_amount: Decimal | None
    total_price: Decimal


@dataclass
class SaleDetailDTO:
    id: UUID
    org_id: UUID
    store_id: UUID
    employee_id: UUID
    employee_name: str | None
    payment_method: str | None
    total_amount: Decimal
    total_discount: Decimal | None
    total_cost: Decimal | None
    total_profit: Decimal | None
    status: str | None
    notes: str | None
    created_at: datetime
    products: list[SaleDetailProductDTO]
