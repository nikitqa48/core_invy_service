from sqlalchemy import Column, Date, ForeignKey, Integer, Numeric, String, Text
from sqlalchemy.dialects.postgresql import UUID

from infrastructure.database.postgres.models.base import BaseModel


class Receipt(BaseModel):
    __tablename__ = "receipt"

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
    supplier_id = Column(
        UUID(as_uuid=True),
        ForeignKey("supplier.id"),
        nullable=False,
        comment="Идентификатор поставщика",
    )
    receipt_date = Column(
        Date,
        nullable=False,
        comment="Дата приёмки",
    )
    invoice_number = Column(
        String(100),
        nullable=True,
        comment="Номер накладной",
    )
    notes = Column(
        Text,
        nullable=True,
        comment="Заметки",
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
    status = Column(
        String,
        nullable=True,
        comment="Статус приёмки",
    )
    total_products = Column(
        Integer,
        nullable=True,
        comment="Количество товаров",
    )
    total_amount = Column(
        Numeric(12, 2),
        nullable=True,
        comment="Общая сумма",
    )
