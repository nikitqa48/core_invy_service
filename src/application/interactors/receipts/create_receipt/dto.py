from dataclasses import dataclass
from datetime import date
from decimal import Decimal
from uuid import UUID

from domain.entities.token import TokenPayload


@dataclass
class ReceiptProductInput:
    product_id: UUID
    quantity: int
    purchase_price: Decimal


@dataclass
class CreateReceiptCommand:
    token_payload: TokenPayload
    supplier_id: UUID
    products: list[ReceiptProductInput]
    store_id: UUID | None = None
    stock_id: UUID | None = None
    receipt_date: date | None = None
    invoice_number: str | None = None
    notes: str | None = None
