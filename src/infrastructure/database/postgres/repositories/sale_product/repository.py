from dataclasses import asdict
from uuid import UUID

from sqlalchemy import select

from application.dto.repository.sale_product.query import CreateSaleProductQuery
from application.interface.sale_product_repository import ISaleProductRepository
from domain.entities.sale_product import SaleProductEntity
from infrastructure.database.postgres.exceptions_converter import exception_mapper
from infrastructure.database.postgres.models.sale_product import SaleProduct
from infrastructure.database.postgres.repositories.base import BaseRepository


class SaleProductRepository(
    BaseRepository[SaleProduct, SaleProductEntity],
    ISaleProductRepository,
):

    model = SaleProduct

    @exception_mapper
    async def create_many(self, queries: list[CreateSaleProductQuery]) -> list[SaleProductEntity]:
        models = [SaleProduct(**asdict(q)) for q in queries]
        self.session.add_all(models)
        await self.session.flush()
        return [self.converter.to_domain(m) for m in models]

    @exception_mapper
    async def get_by_sale_id(self, sale_id: UUID) -> list[SaleProductEntity]:
        stmt = select(SaleProduct).where(SaleProduct.sale_id == sale_id)
        result = await self.session.execute(stmt)
        return [self.converter.to_domain(m) for m in result.scalars().all()]
