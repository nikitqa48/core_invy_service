from dataclasses import dataclass
from decimal import Decimal
from uuid import UUID

from application.common_query import PaginatingFields
from domain.entities.token import TokenPayload
from domain.enums import SaleType


@dataclass
class GetProductsListCommand:
    pagination: PaginatingFields
    token_payload: TokenPayload
    search: str | None = None


@dataclass
class ProductListItemDTO:
    id: UUID
    name: str
    sku: str | None
    barcode: str | None
    sell_price: Decimal | None
    sale_type: SaleType | None
    image_url: str | None
    min_stock_threshold: int
    stock_quantity: int


@dataclass
class ProductListCountsDTO:
    all: int
    low: int
    out: int


@dataclass
class ProductListResultDTO:
    items: list[ProductListItemDTO]
    total: int
    counts: ProductListCountsDTO
