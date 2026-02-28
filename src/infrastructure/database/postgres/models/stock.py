from sqlalchemy import Boolean, Column, String, text
from sqlalchemy.dialects.postgresql import UUID

from infrastructure.database.postgres.models.base import BaseModel


class Stock(BaseModel):
    __tablename__ = "stock"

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
    name = Column(
        String(255),
        nullable=False,
        comment="Название склада",
    )
    is_default = Column(
        Boolean,
        nullable=False,
        default=False,
        server_default=text("false"),
        comment="Склад по умолчанию",
    )
