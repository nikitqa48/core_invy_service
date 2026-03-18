from dataclasses import dataclass
from datetime import datetime
from uuid import UUID

from domain.enums import StockMovementType


@dataclass
class StockMovementEntity:
    id: UUID
    org_id: UUID
    store_id: UUID
    stock_id: UUID
    product_id: UUID
    type: StockMovementType
    quantity: int
    reference_id: UUID
    is_active: bool
    created_at: datetime
    updated_at: datetime
