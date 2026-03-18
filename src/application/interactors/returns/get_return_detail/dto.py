from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from uuid import UUID

from domain.entities.token import TokenPayload


@dataclass
class GetReturnDetailCommand:
    return_id: UUID
    token_payload: TokenPayload


@dataclass
class ReturnDetailProductDTO:
    id: UUID
    sale_product_id: UUID
    product_id: UUID
    product_name: str
    quantity: Decimal
    unit_price: Decimal
    total_price: Decimal


@dataclass
class ReturnDetailDTO:
    id: UUID
    org_id: UUID
    store_id: UUID
    sale_id: UUID
    employee_id: UUID
    reason: str | None
    refund_method: str | None
    total_amount: Decimal
    created_at: datetime
    products: list[ReturnDetailProductDTO]
