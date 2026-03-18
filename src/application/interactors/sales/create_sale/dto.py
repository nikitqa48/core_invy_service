from dataclasses import dataclass
from decimal import Decimal
from uuid import UUID

from domain.entities.token import TokenPayload
from domain.enums import PaymentMethod


@dataclass
class SaleProductInput:
    product_id: UUID
    quantity: Decimal
    unit_price: Decimal
    discount_amount: Decimal = Decimal(0)


@dataclass
class CreateSaleCommand:
    token_payload: TokenPayload
    payment_method: PaymentMethod
    products: list[SaleProductInput]
    store_id: UUID | None = None
    stock_id: UUID | None = None
    notes: str | None = None
