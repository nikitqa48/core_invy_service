from dataclasses import dataclass
from datetime import datetime
from uuid import UUID

from domain.enums import SaleType


@dataclass
class ProductEntity:
    id: UUID
    org_id: UUID
    name: str
    sku: str | None
    barcode: str | None
    sale_type: SaleType | None
    image_url: str | None
    is_active: bool
    created_at: datetime | None = None
    updated_at: datetime | None = None
