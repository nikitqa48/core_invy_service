from datetime import datetime
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel, Field

from domain.enums import SaleType, StockMovementType


class GetProductsListRequest(BaseModel):
    limit: int = Field(default=100, ge=1, le=250)
    offset: int = Field(default=0, ge=0)
    search: str | None = Field(default=None)


class ProductResponse(BaseModel):
    id: UUID
    name: str
    sku: str | None
    barcode: str | None
    sell_price: Decimal | None
    sale_type: SaleType | None
    image_url: str | None
    min_stock_threshold: int
    stock_quantity: int


class CountsResponse(BaseModel):
    all: int
    low: int
    out: int


class GetProductsListResponse(BaseModel):
    items: list[ProductResponse]
    total: int
    counts: CountsResponse


class AttributeInput(BaseModel):
    key: str
    value: str


class CreateProductRequest(BaseModel):
    name: str
    sku: str
    sell_price: Decimal = Field(gt=0)
    sale_type: SaleType
    barcode: str | None = None
    image: str | None = None
    attributes: list[AttributeInput] = Field(default_factory=list)
    stock_id: UUID | None = None
    quantity: int = Field(default=0, ge=0)
    min_stock_threshold: int = Field(default=0, ge=0)


class UpdateProductRequest(BaseModel):
    name: str | None = None
    sku: str | None = None
    barcode: str | None = None
    sale_type: SaleType | None = None
    image: str | None = None
    remove_image: bool = False
    sell_price: Decimal | None = None
    min_stock_threshold: int | None = Field(default=None, ge=0)
    attributes: list[AttributeInput] | None = None


class AttributeResponse(BaseModel):
    id: UUID
    key: str
    value: str


class StockResponse(BaseModel):
    stock_id: UUID
    stock_name: str
    quantity: int


class MovementResponse(BaseModel):
    type: StockMovementType
    quantity: int
    stock_name: str
    reference_id: UUID
    created_at: datetime


class ProductDetailResponse(BaseModel):
    id: UUID
    name: str
    sku: str | None
    barcode: str | None
    sale_type: SaleType | None
    image_url: str | None
    is_active: bool
    sell_price: Decimal | None
    min_stock_threshold: int
    attributes: list[AttributeResponse]
    stocks: list[StockResponse]
    total_quantity: int
    monthly_sales_amount: Decimal
    recent_movements: list[MovementResponse]
    created_at: datetime
    updated_at: datetime
