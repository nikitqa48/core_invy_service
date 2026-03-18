from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from uuid import UUID


@dataclass
class StoreProductEntity:
    id: UUID
    store_id: UUID
    product_id: UUID
    sell_price: Decimal
    min_stock: int
    is_active: bool
    created_at: datetime | None = None
    updated_at: datetime | None = None
