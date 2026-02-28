from sqlalchemy import Column, ForeignKey, Numeric, String
from sqlalchemy.dialects.postgresql import UUID

from infrastructure.database.postgres.models.base import BaseModel


class ReturnProduct(BaseModel):
    __tablename__ = "return_product"

    return_id = Column(
        UUID(as_uuid=True),
        ForeignKey("return.id"),
        nullable=False,
        comment="Идентификатор возврата",
    )
    sale_product_id = Column(
        UUID(as_uuid=True),
        ForeignKey("sale_product.id"),
        nullable=False,
        comment="Идентификатор проданного товара",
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
        Numeric(10, 3),
        nullable=False,
        comment="Количество",
    )
    unit_price = Column(
        Numeric(12, 2),
        nullable=False,
        comment="Цена за единицу",
    )
    total_price = Column(
        Numeric(12, 2),
        nullable=False,
        comment="Общая стоимость",
    )
    created_at = None
    updated_at = None
    is_active = None
