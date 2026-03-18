from dataclasses import dataclass, field
from decimal import Decimal
from uuid import UUID

from domain.entities.token import TokenPayload
from domain.enums import SaleType


@dataclass
class AttributeInput:
    key: str
    value: str


@dataclass
class CreateProductCommand:
    token_payload: TokenPayload
    name: str
    sku: str
    sell_price: Decimal
    sale_type: SaleType
    barcode: str | None = None
    image: str | None = None
    attributes: list[AttributeInput] = field(default_factory=list)
    stock_id: UUID | None = None
    quantity: int = 0
    min_stock_threshold: int = 0
