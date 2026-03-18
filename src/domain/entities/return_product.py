from dataclasses import dataclass
from decimal import Decimal
from uuid import UUID


@dataclass
class ReturnProductEntity:
    id: UUID
    return_id: UUID
    sale_product_id: UUID
    product_id: UUID
    product_name: str
    quantity: Decimal
    unit_price: Decimal
    total_price: Decimal
