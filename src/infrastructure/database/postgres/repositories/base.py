from typing import Generic, TypeVar
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from application.common_query import PaginatingFields
from application.interface.repository import BaseRepository
from infrastructure.database.postgres.converters.base import BaseConverter
from infrastructure.database.postgres.models.base import BaseModel

M = TypeVar("M", bound=BaseModel)
D = TypeVar("D")


class SQLAlchemyBaseRepository(BaseRepository[D], Generic[M, D]):

    model: type[M]

    def __init__(self, session: AsyncSession, converter: BaseConverter[M, D]) -> None:
        self.session = session
        self.converter = converter

    async def get_by_id(self, obj_id: UUID) -> D | None:
        result = await self.session.get(self.model, obj_id)
        return self.converter.to_domain(result) if result else None

    async def get_list(self, pagination: PaginatingFields, search: str | None = None) -> list[D]:
        statement = (
            select(self.model)
            .offset(pagination.offset)
            .limit(pagination.limit)
        )
        result = await self.session.execute(statement)
        return [self.converter.to_domain(row) for row in result.scalars().all()]

    async def create(self, obj: D) -> D:
        model = self.converter.to_model(obj)
        self.session.add(model)
        return self.converter.to_domain(model)

    async def update(self, obj: D) -> D:
        model = self.converter.to_model(obj)
        merged = await self.session.merge(model)
        return self.converter.to_domain(merged)

    async def delete(self, obj_id: UUID) -> None:
        obj = await self.session.get(self.model, obj_id)
        if obj:
            await self.session.delete(obj)
