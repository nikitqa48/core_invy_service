from dataclasses import dataclass
from datetime import datetime
from uuid import UUID


@dataclass
class InventoryProductEntity:
    id: UUID
    inventory_id: UUID
    product_id: UUID
    product_name: str
    expected_quantity: int
    actual_quantity: int
    difference: int
    is_active: bool
    created_at: datetime
    updated_at: datetime
