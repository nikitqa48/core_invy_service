from dataclasses import dataclass, field
from datetime import date
from uuid import UUID

from domain.entities.token import TokenPayload


@dataclass
class InventoryItemInput:
    product_id: UUID
    product_name: str
    actual_quantity: int


@dataclass
class CreateInventoryCommand:
    token_payload: TokenPayload
    inventory_date: date
    items: list[InventoryItemInput]
    stock_id: UUID | None = None
    notes: str | None = None
