from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from uuid import UUID

from domain.enums import SaleType


@dataclass
class SaleProductEntity:
    id: UUID
    sale_id: UUID
    product_id: UUID
    product_name: str
    sale_type: SaleType | None
    quantity: Decimal
    unit_price: Decimal
    discount_amount: Decimal | None
    total_price: Decimal
    purchase_price: Decimal | None
    profit: Decimal | None
    returned_quantity: Decimal | None
    is_active: bool
    created_at: datetime
    updated_at: datetime
