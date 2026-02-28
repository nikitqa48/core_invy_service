import uuid

from sqlalchemy import Column, text
from sqlalchemy.dialects.postgresql import UUID

from infrastructure.database.postgres.repositories.declarative import Base


class BaseModel(Base):
    __abstract__ = True

    id = Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
        server_default=text("gen_random_uuid()"),
        nullable=False,
        comment="Идентификатор",
    )
    created_at = Column(
        DateTime(timezone=True),
        index=True,
        nullable=False,
        default=func.now(),
        server_default=func.now(),
        comment="Дата и время создания",
    )
    updated_at = Column(
        DateTime(timezone=True),
        index=True,
        nullable=False,
        default=func.now(),
        server_default=func.now(),
        comment="Дата и время обновления",
    )
    is_active = Column(
        Boolean,
        nullable=False,
        comment="Логическое удаление объекта",
        default=True,
        server_default=expression.true(),
    )

    def dict(self) -> dict:
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}
