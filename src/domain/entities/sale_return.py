from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from uuid import UUID

from domain.enums import RefundMethod


@dataclass
class SaleReturnEntity:
    id: UUID
    org_id: UUID
    store_id: UUID
    sale_id: UUID
    employee_id: UUID
    reason: str | None
    refund_method: RefundMethod | None
    total_amount: Decimal
    created_at: datetime
