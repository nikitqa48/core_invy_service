from sqlalchemy import Column, Numeric, String, Text, text
from sqlalchemy.dialects.postgresql import UUID

from infrastructure.database.postgres.models.base import BaseModel


class Sale(BaseModel):
    __tablename__ = "sale"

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
    employee_id = Column(
        UUID(as_uuid=True),
        nullable=False,
        comment="Идентификатор сотрудника",
    )
    employee_name = Column(
        String(255),
        nullable=True,
        comment="ФИО сотрудника",
    )
    payment_method = Column(
        String,
        nullable=True,
        comment="Способ оплаты",
    )
    total_amount = Column(
        Numeric(12, 2),
        nullable=False,
        comment="Общая сумма",
    )
    total_discount = Column(
        Numeric(12, 2),
        nullable=True,
        default=0,
        server_default=text("0"),
        comment="Общая скидка",
    )
    total_cost = Column(
        Numeric(12, 2),
        nullable=True,
        comment="Общая себестоимость",
    )
    total_profit = Column(
        Numeric(12, 2),
        nullable=True,
        comment="Общая прибыль",
    )
    status = Column(
        String,
        nullable=True,
        comment="Статус продажи",
    )
    notes = Column(
        Text,
        nullable=True,
        comment="Заметки",
    )
