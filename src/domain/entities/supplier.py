from dataclasses import dataclass
from datetime import datetime
from uuid import UUID


@dataclass
class SupplierEntity:
    id: UUID
    org_id: UUID
    name: str
    phone: str | None
    email: str | None
    company: str | None
    notes: str | None
    is_active: bool
    created_at: datetime
    updated_at: datetime
