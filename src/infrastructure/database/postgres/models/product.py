from sqlalchemy import Column, String, Text
from sqlalchemy.dialects.postgresql import UUID

from infrastructure.database.postgres.models.base import BaseModel


class Product(BaseModel):
    __tablename__ = "product"

    org_id = Column(
        UUID(as_uuid=True),
        nullable=False,
        comment="Идентификатор организации",
    )
    name = Column(
        String(255),
        nullable=False,
        comment="Название продукта",
    )
    sku = Column(
        String(100),
        nullable=True,
        comment="Артикул",
    )
    barcode = Column(
        String(100),
        nullable=True,
        comment="Штрихкод",
    )
    sale_type = Column(
        String,
        nullable=True,
        comment="Тип продажи (PIECE, WEIGHT)",
    )
    image_url = Column(
        Text,
        nullable=True,
        comment="URL изображения",
    )
