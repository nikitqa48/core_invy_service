from dataclasses import dataclass
from datetime import datetime
from uuid import UUID


@dataclass
class StockBalanceEntity:
    id: UUID
    org_id: UUID
    store_id: UUID
    stock_id: UUID
    product_id: UUID
    quantity: int
    is_active: bool
    created_at: datetime
    updated_at: datetime

