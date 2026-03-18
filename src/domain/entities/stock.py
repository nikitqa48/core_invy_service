from dataclasses import dataclass
from datetime import datetime
from uuid import UUID


@dataclass
class StockEntity:
    id: UUID
    org_id: UUID
    store_id: UUID
    name: str
    is_default: bool
    is_active: bool
    created_at: datetime
    updated_at: datetime
