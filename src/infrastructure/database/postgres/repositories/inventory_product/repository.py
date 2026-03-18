from dataclasses import asdict
from uuid import UUID

from sqlalchemy import select

from application.dto.repository.inventory_product.query import CreateInventoryProductQuery
from application.interface.inventory_product_repository import IInventoryProductRepository
from domain.entities.inventory_product import InventoryProductEntity
from infrastructure.database.postgres.exceptions_converter import exception_mapper
from infrastructure.database.postgres.models.inventory_product import InventoryProduct
from infrastructure.database.postgres.repositories.base import BaseRepository


class InventoryProductRepository(
    BaseRepository[InventoryProduct, InventoryProductEntity],
    IInventoryProductRepository,
):

    model = InventoryProduct

    @exception_mapper
    async def create_many(self, queries: list[CreateInventoryProductQuery]) -> list[InventoryProductEntity]:
        models = [InventoryProduct(**asdict(q)) for q in queries]
        self.session.add_all(models)
        await self.session.flush()
        return [self.converter.to_domain(m) for m in models]

    @exception_mapper
    async def get_by_inventory_id(self, inventory_id: UUID) -> list[InventoryProductEntity]:
        stmt = select(InventoryProduct).where(InventoryProduct.inventory_id == inventory_id)
        result = await self.session.execute(stmt)
        return [self.converter.to_domain(m) for m in result.scalars().all()]
