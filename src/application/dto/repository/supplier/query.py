from dataclasses import dataclass
from uuid import UUID


@dataclass
class CreateSupplierQuery:
    org_id: UUID
    name: str
    phone: str | None = None
    email: str | None = None
    company: str | None = None
    notes: str | None = None
