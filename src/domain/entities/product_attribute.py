from dataclasses import dataclass
from uuid import UUID


@dataclass
class ProductAttributeEntity:
    id: UUID
    product_id: UUID
    key: str
    value: str
