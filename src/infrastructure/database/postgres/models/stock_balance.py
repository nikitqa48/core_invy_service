from sqlalchemy import Column, ForeignKey, Integer, UniqueConstraint, text
from sqlalchemy.dialects.postgresql import UUID

from infrastructure.database.postgres.models.base import BaseModel


class StockBalance(BaseModel):
    __tablename__ = "stock_balance"
    __table_args__ = (
        UniqueConstraint("stock_id", "product_id"),
    )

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
    product_id = Column(
        UUID(as_uuid=True),
        nullable=False,
        comment="Идентификатор продукта",
    )
    quantity = Column(
        Integer,
        nullable=False,
        default=0,
        server_default=text("0"),
        comment="Количество",
    )
    created_at = None
    is_active = None
