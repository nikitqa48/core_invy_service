from dataclasses import dataclass
from uuid import UUID


@dataclass
class CreateStockMovementQuery:
    org_id: UUID
    store_id: UUID
    stock_id: UUID
    product_id: UUID
    type: str
    quantity: int
    reference_id: UUID
