from dataclasses import dataclass
from uuid import UUID


@dataclass
class CreateStockBalanceQuery:
    org_id: UUID
    store_id: UUID
    stock_id: UUID
    product_id: UUID
    quantity: int = 0
