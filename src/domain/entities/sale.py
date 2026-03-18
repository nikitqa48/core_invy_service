from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from uuid import UUID

from domain.enums import PaymentMethod, SaleStatus


@dataclass
class SaleEntity:
    id: UUID
    org_id: UUID
    store_id: UUID
    employee_id: UUID
    employee_name: str | None
    payment_method: PaymentMethod | None
    total_amount: Decimal
    total_discount: Decimal | None
    total_cost: Decimal | None
    total_profit: Decimal | None
    status: SaleStatus | None
    notes: str | None
    is_active: bool
    created_at: datetime
    updated_at: datetime
