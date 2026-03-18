from dataclasses import dataclass
from uuid import UUID


@dataclass
class CreateInventoryProductQuery:
    inventory_id: UUID
    product_id: UUID
    product_name: str
    expected_quantity: int
    actual_quantity: int
    difference: int
