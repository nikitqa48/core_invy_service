from sqlalchemy import Column, ForeignKey, Integer, Numeric, String
from sqlalchemy.dialects.postgresql import UUID

from infrastructure.database.postgres.models.base import BaseModel


class ReceiptItem(BaseModel):
    __tablename__ = "receipt_item"

    receipt_id = Column(
        UUID(as_uuid=True),
        ForeignKey("receipt.id"),
        nullable=False,
        comment="Идентификатор приёмки",
    )
    product_id = Column(
        UUID(as_uuid=True),
        nullable=False,
        comment="Идентификатор продукта",
    )
    product_name = Column(
        String(255),
        nullable=False,
        comment="Название продукта",
    )
    quantity = Column(
        Integer,
        nullable=False,
        comment="Количество",
    )
    purchase_price = Column(
        Numeric(12, 2),
        nullable=False,
        comment="Закупочная цена",
    )
    total_price = Column(
        Numeric(12, 2),
        nullable=False,
        comment="Общая стоимость",
    )
    created_at = None
    updated_at = None
    is_active = None
