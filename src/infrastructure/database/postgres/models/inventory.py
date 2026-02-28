from sqlalchemy import Column, Date, ForeignKey, Integer, Numeric, String, Text, text
from sqlalchemy.dialects.postgresql import UUID

from infrastructure.database.postgres.models.base import BaseModel


class Inventory(BaseModel):
    __tablename__ = "inventory"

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
    stock_id = Column(
        UUID(as_uuid=True),
        ForeignKey("stock.id"),
        nullable=False,
        comment="Идентификатор склада",
    )
    employee_id = Column(
        UUID(as_uuid=True),
        nullable=False,
        comment="Идентификатор сотрудника",
    )
    inventory_date = Column(
        Date,
        nullable=False,
        comment="Дата инвентаризации",
    )
    notes = Column(
        Text,
        nullable=True,
        comment="Заметки",
    )
    total_checked = Column(
        Integer,
        nullable=True,
        default=0,
        server_default=text("0"),
        comment="Всего проверено",
    )
    total_matched = Column(
        Integer,
        nullable=True,
        default=0,
        server_default=text("0"),
        comment="Всего совпало",
    )
    total_discrepancy = Column(
        Integer,
        nullable=True,
        default=0,
        server_default=text("0"),
        comment="Всего расхождений",
    )
    shortage_amount = Column(
        Numeric(12, 2),
        nullable=True,
        default=0,
        server_default=text("0"),
        comment="Сумма недостачи",
    )
    surplus_amount = Column(
        Numeric(12, 2),
        nullable=True,
        default=0,
        server_default=text("0"),
        comment="Сумма излишков",
    )
    status = Column(
        String,
        nullable=True,
        comment="Статус инвентаризации",
    )
