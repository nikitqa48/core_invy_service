from dataclasses import dataclass
from uuid import UUID


@dataclass
class CreateProductAttributeQuery:
    product_id: UUID
    key: str
    value: str
