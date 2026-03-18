from dataclasses import dataclass
from decimal import Decimal
from uuid import UUID


@dataclass
class CreateStoreProductQuery:
    store_id: UUID
    product_id: UUID
    sell_price: Decimal
    min_stock: int = 0


@dataclass
class UpdateStoreProductQuery:
    sell_price: Decimal | None = None
    min_stock: int | None = None
