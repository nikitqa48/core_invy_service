from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from uuid import UUID

from domain.entities.token import TokenPayload
from domain.enums import SaleType, StockMovementType


@dataclass
class GetProductDetailCommand:
    product_id: UUID
    token_payload: TokenPayload


@dataclass
class ProductAttributeDTO:
    id: UUID
    key: str
    value: str


@dataclass
class ProductStockDTO:
    stock_id: UUID
    stock_name: str
    quantity: int


@dataclass
class ProductMovementDTO:
    type: StockMovementType
    quantity: int
    stock_name: str
    reference_id: UUID
    created_at: datetime


@dataclass
class ProductDetailDTO:
    id: UUID
    name: str
    sku: str | None
    barcode: str | None
    sale_type: SaleType | None
    image_url: str | None
    is_active: bool
    sell_price: Decimal | None
    min_stock_threshold: int
    attributes: list[ProductAttributeDTO]
    stocks: list[ProductStockDTO]
    total_quantity: int
    monthly_sales_amount: Decimal
    recent_movements: list[ProductMovementDTO]
    created_at: datetime
    updated_at: datetime
