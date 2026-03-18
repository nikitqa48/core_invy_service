from dataclasses import asdict
from uuid import UUID

from sqlalchemy import select

from application.dto.repository.return_product.query import CreateReturnProductQuery
from application.interface.return_product_repository import IReturnProductRepository
from domain.entities.return_product import ReturnProductEntity
from infrastructure.database.postgres.exceptions_converter import exception_mapper
from infrastructure.database.postgres.models.return_product import ReturnProduct
from infrastructure.database.postgres.repositories.base import BaseRepository


class ReturnProductRepository(
    BaseRepository[ReturnProduct, ReturnProductEntity],
    IReturnProductRepository,
):

    model = ReturnProduct

    @exception_mapper
    async def create_many(self, queries: list[CreateReturnProductQuery]) -> list[ReturnProductEntity]:
        models = [ReturnProduct(**asdict(q)) for q in queries]
        self.session.add_all(models)
        await self.session.flush()
        return [self.converter.to_domain(m) for m in models]

    @exception_mapper
    async def get_by_return_id(self, return_id: UUID) -> list[ReturnProductEntity]:
        stmt = select(ReturnProduct).where(ReturnProduct.return_id == return_id)
        result = await self.session.execute(stmt)
        return [self.converter.to_domain(m) for m in result.scalars().all()]
