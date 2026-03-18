from dataclasses import dataclass
from uuid import UUID

from domain.enums import SaleType


@dataclass
class CreateProductQuery:
    org_id: UUID
    name: str
    sku: str | None = None
    barcode: str | None = None
    sale_type: SaleType | None = None
    image_url: str | None = None


@dataclass
class UpdateProductQuery:
    name: str | None = None
    sku: str | None = None
    barcode: str | None = None
    sale_type: SaleType | None = None
    image_url: str | None = None
    is_active: bool | None = None
