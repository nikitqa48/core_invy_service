from sqlalchemy import Column, ForeignKey, Integer, Numeric, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID

from infrastructure.database.postgres.models.base import BaseModel


class StoreProduct(BaseModel):
    __tablename__ = "store_product"
    __table_args__ = (
        UniqueConstraint("store_id", "product_id"),
    )

    store_id = Column(
        UUID(as_uuid=True),
        nullable=False,
        comment="Идентификатор магазина",
    )
    product_id = Column(
        UUID(as_uuid=True),
        ForeignKey("product.id"),
        nullable=False,
        comment="Идентификатор продукта",
    )
    sell_price = Column(
        Numeric(12, 2),
        nullable=False,
        comment="Цена продажи",
    )
    min_stock = Column(
        Integer,
        nullable=False,
        default=0,
        comment="Минимальный порог остатка",
    )
