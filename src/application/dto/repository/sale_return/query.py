from dataclasses import dataclass
from decimal import Decimal
from uuid import UUID


@dataclass
class CreateSaleReturnQuery:
    org_id: UUID
    store_id: UUID
    sale_id: UUID
    employee_id: UUID
    reason: str | None
    refund_method: str | None
    total_amount: Decimal
