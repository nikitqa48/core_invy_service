from dataclasses import dataclass
from uuid import UUID
from domain.entities.permissions import Permissions


@dataclass
class TokenPayload:
    sub: UUID
    org_id: UUID
    store_id: UUID
    is_owner: bool
    permissions: Permissions
    first_name: str
    last_name: str
    iat: int
    exp: int
    jti: str
