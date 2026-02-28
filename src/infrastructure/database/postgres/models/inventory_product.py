from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.dialects.postgresql import UUID

from infrastructure.database.postgres.models.base import BaseModel


class InventoryProduct(BaseModel):
    __tablename__ = "inventory_product"

    inventory_id = Column(
        UUID(as_uuid=True),
        ForeignKey("inventory.id"),
        nullable=False,
        comment="Идентификатор инвентаризации",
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
    expected_quantity = Column(
        Integer,
        nullable=False,
        comment="Ожидаемое количество",
    )
    actual_quantity = Column(
        Integer,
        nullable=False,
        comment="Фактическое количество",
    )
    difference = Column(
        Integer,
        nullable=False,
        comment="Разница",
    )