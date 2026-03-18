from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal
from uuid import UUID

from domain.entities.token import TokenPayload


@dataclass
class GetReceiptDetailCommand:
    receipt_id: UUID
    token_payload: TokenPayload


@dataclass
class ReceiptDetailProductDTO:
    id: UUID
    product_id: UUID
    product_name: str
    quantity: int
    purchase_price: Decimal
    total_price: Decimal


@dataclass
class ReceiptDetailDTO:
    id: UUID
    org_id: UUID
    store_id: UUID
    stock_id: UUID
    supplier_id: UUID
    employee_id: UUID
    employee_name: str | None
    receipt_date: date
    invoice_number: str | None
    notes: str | None
    status: str | None
    total_products: int | None
    total_amount: Decimal | None
    created_at: datetime
    products: list[ReceiptDetailProductDTO]
