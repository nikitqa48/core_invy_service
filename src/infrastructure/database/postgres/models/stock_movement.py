from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.dialects.postgresql import UUID

from infrastructure.database.postgres.models.base import BaseModel


class StockMovement(BaseModel):
    __tablename__ = "stock_movement"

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
    type = Column(
        String,
        nullable=False,
        comment="Тип движения",
    )
    quantity = Column(
        Integer,
        nullable=False,
        comment="Количество",
    )
    reference_id = Column(
        UUID(as_uuid=True),
        nullable=False,
        comment="Идентификатор связанного документа",
    )
    updated_at = None
    is_active = None
