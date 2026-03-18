from sqlalchemy import Column, ForeignKey, String
from sqlalchemy.dialects.postgresql import UUID

from infrastructure.database.postgres.models.base import BaseModel


class ProductAttribute(BaseModel):
    __tablename__ = "product_attribute"

    product_id = Column(
        UUID(as_uuid=True),
        ForeignKey("product.id"),
        nullable=False,
        comment="Идентификатор продукта",
    )
    key = Column(
        String(255),
        nullable=False,
        comment="Ключ атрибута",
    )
    value = Column(
        String(255),
        nullable=False,
        comment="Значение атрибута",
    )
