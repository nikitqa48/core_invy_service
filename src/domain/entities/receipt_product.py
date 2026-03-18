from dataclasses import dataclass
from decimal import Decimal
from uuid import UUID


@dataclass
class ReceiptProductEntity:
    id: UUID
    receipt_id: UUID
    product_id: UUID
    product_name: str
    quantity: int
    purchase_price: Decimal
    total_price: Decimal
