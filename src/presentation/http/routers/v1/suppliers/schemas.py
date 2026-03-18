from uuid import UUID

from pydantic import BaseModel


class CreateSupplierRequest(BaseModel):
    name: str
    phone: str | None = None
    email: str | None = None
    company: str | None = None
    notes: str | None = None


class SupplierResponse(BaseModel):
    id: UUID
    org_id: UUID
    name: str
    phone: str | None
    email: str | None
    company: str | None
    notes: str | None
