from sqlalchemy import Column, String, Text
from sqlalchemy.dialects.postgresql import UUID

from infrastructure.database.postgres.models.base import BaseModel


class Supplier(BaseModel):
    __tablename__ = "supplier"

    org_id = Column(
        UUID(as_uuid=True),
        nullable=False,
        comment="Идентификатор организации",
    )
    name = Column(
        String(255),
        nullable=False,
        comment="Название поставщика",
    )
    phone = Column(
        String(20),
        nullable=True,
        comment="Телефон",
    )
    email = Column(
        String(255),
        nullable=True,
        comment="Электронная почта",
    )
    company = Column(
        String(255),
        nullable=True,
        comment="Компания",
    )
    notes = Column(
        Text,
        nullable=True,
        comment="Заметки",
    )
