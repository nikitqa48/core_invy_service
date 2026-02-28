from sqlalchemy import Column, ForeignKey, Numeric, String, Text
from sqlalchemy.dialects.postgresql import UUID

from infrastructure.database.postgres.models.base import BaseModel


class SaleReturn(BaseModel):
    __tablename__ = "return"

    org_id = Column(
        UUID(as_uuid=True),
        nullable=False,
        comment="Идентификатор организации",
    )
    store_id = Column(
        UUID(as_uuid=True),
        nullable=False,
        comment="Идентификатор магазина",
    )
    sale_id = Column(
        UUID(as_uuid=True),
        ForeignKey("sale.id"),
        nullable=False,
        comment="Идентификатор продажи",
    )
    employee_id = Column(
        UUID(as_uuid=True),
        nullable=False,
        comment="Идентификатор сотрудника",
    )
    reason = Column(
        Text,
        nullable=True,
        comment="Причина возврата",
    )
    refund_method = Column(
        String,
        nullable=True,
        comment="Способ возврата",
    )
    total_amount = Column(
        Numeric(12, 2),
        nullable=False,
        comment="Общая сумма возврата",
    )
    updated_at = None
    is_active = None
