from dataclasses import dataclass
from decimal import Decimal
from uuid import UUID

from domain.entities.token import TokenPayload
from domain.enums import RefundMethod


@dataclass
class ReturnProductInput:
    sale_product_id: UUID
    product_id: UUID
    quantity: Decimal
    unit_price: Decimal


@dataclass
class CreateReturnCommand:
    token_payload: TokenPayload
    sale_id: UUID
    refund_method: RefundMethod
    products: list[ReturnProductInput]
    store_id: UUID | None = None
    stock_id: UUID | None = None
    reason: str | None = None
