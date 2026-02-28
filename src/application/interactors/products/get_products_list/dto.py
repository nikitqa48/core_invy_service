from dataclasses import dataclass
from application.common_query import PaginatingFields
from domain.entities.token import TokenPayload


@dataclass
class GetProductsListCommand:
    pagination: PaginatingFields
    token_payload: TokenPayload
    search: str | None = None
