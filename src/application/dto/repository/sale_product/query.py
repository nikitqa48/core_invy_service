from dataclasses import dataclass
from decimal import Decimal
from uuid import UUID


@dataclass
class CreateSaleProductQuery:
    sale_id: UUID
    product_id: UUID
    product_name: str
    sale_type: str | None
    quantity: Decimal
    unit_price: Decimal
    discount_amount: Decimal
    total_price: Decimal
