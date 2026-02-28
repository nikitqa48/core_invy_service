from sqlalchemy import Column, ForeignKey, Numeric, String, text
from sqlalchemy.dialects.postgresql import UUID

from infrastructure.database.postgres.models.base import BaseModel


class SaleProduct(BaseModel):
    __tablename__ = "sale_product"

    sale_id = Column(
        UUID(as_uuid=True),
        ForeignKey("sale.id"),
        nullable=False,
        comment="Идентификатор продажи",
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
    sale_type = Column(
        String,
        nullable=True,
        comment="Тип продажи",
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
    discount_amount = Column(
        Numeric(12, 2),
        nullable=True,
        default=0,
        server_default=text("0"),
        comment="Сумма скидки",
    )
    total_price = Column(
        Numeric(12, 2),
        nullable=False,
        comment="Общая стоимость",
    )
    purchase_price = Column(
        Numeric(12, 2),
        nullable=True,
        comment="Закупочная цена",
    )
    profit = Column(
        Numeric(12, 2),
        nullable=True,
        comment="Прибыль",
    )
    returned_quantity = Column(
        Numeric(10, 3),
        nullable=True,
        default=0,
        server_default=text("0"),
        comment="Возвращённое количество",
    )
