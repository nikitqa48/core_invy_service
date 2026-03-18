from dataclasses import dataclass

from domain.entities.token import TokenPayload


@dataclass
class GetSuppliersListCommand:
    token_payload: TokenPayload
