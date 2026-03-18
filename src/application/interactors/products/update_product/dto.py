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
class UpdateProductCommand:
    token_payload: TokenPayload
    product_id: UUID
    name: str | None = None
    sku: str | None = None
    barcode: str | None = None
    sale_type: SaleType | None = None
    image: str | None = None
    remove_image: bool = False
    sell_price: Decimal | None = None
    min_stock_threshold: int | None = None
    attributes: list[AttributeInput] | None = None
