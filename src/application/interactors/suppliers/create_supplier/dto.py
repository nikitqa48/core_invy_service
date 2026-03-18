from dataclasses import dataclass

from domain.entities.token import TokenPayload


@dataclass
class CreateSupplierCommand:
    token_payload: TokenPayload
    name: str
    phone: str | None = None
    email: str | None = None
    company: str | None = None
    notes: str | None = None
