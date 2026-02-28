from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, Field

from domain.enums import SaleType


class GetProductsListRequest(BaseModel):
    limit: int = Field(default=100, ge=1, le=250)
    offset: int = Field(default=0, ge=0)
    search: str | None = Field(default=None)


class ProductResponse(BaseModel):
    id: UUID
    org_id: UUID
    name: str
    sku: str | None
    barcode: str | None
    sale_type: SaleType | None
    image_url: str | None
    is_active: bool
    created_at: datetime
    updated_at: datetime


class GetProductsListResponse(BaseModel):
    products: list[ProductResponse]
