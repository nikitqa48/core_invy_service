from dataclasses import asdict
from typing import Generic, TypeVar
from uuid import UUID

from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession

from application.common_query import PaginatingFields
from application.interface.repository import IBaseRepository
from infrastructure.database.postgres.converters.base import BaseConverter
from infrastructure.database.postgres.models.base import BaseModel

M = TypeVar("M", bound=BaseModel)
D = TypeVar("D")


class BaseRepository(IBaseRepository[D], Generic[M, D]):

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

    async def update(self, obj_id: UUID, query) -> D:
        values = {k: v for k, v in asdict(query).items() if v is not None}
        statement = (
            update(self.model)
            .where(self.model.id == obj_id)
            .values(**values)
            .returning(self.model)
        )
        result = await self.session.execute(statement)
        updated = result.scalars().one()
        return self.converter.to_domain(updated)

    async def get_by_org_id(self, org_id: UUID) -> list[D]:
        statement = select(self.model).where(self.model.org_id == org_id)
        result = await self.session.execute(statement)
        return [self.converter.to_domain(row) for row in result.scalars().all()]

    async def delete(self, obj_id: UUID) -> None:
        obj = await self.session.get(self.model, obj_id)
        if obj:
            await self.session.delete(obj)
