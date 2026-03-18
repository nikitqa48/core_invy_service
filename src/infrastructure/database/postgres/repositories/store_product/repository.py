from dataclasses import asdict
from uuid import UUID

from sqlalchemy import update

from application.dto.repository.store_product.query import CreateStoreProductQuery, UpdateStoreProductQuery
from application.interface.store_product_repository import IStoreProductRepository
from domain.entities.store_product import StoreProductEntity
from infrastructure.database.postgres.exceptions_converter import exception_mapper
from infrastructure.database.postgres.models.store_product import StoreProduct
from infrastructure.database.postgres.repositories.base import BaseRepository


class StoreProductRepository(BaseRepository[StoreProduct, StoreProductEntity], IStoreProductRepository):

    model = StoreProduct

    @exception_mapper
    async def create(self, query: CreateStoreProductQuery) -> StoreProductEntity:
        model = StoreProduct(**asdict(query))
        self.session.add(model)
        await self.session.flush()
        return self.converter.to_domain(model)

    @exception_mapper
    async def update_by_store_and_product(
        self, store_id: UUID, product_id: UUID, query: UpdateStoreProductQuery,
    ) -> None:
        values = {k: v for k, v in asdict(query).items() if v is not None}
        if not values:
            return
        stmt = (
            update(StoreProduct)
            .where(
                StoreProduct.store_id == store_id,
                StoreProduct.product_id == product_id,
            )
            .values(**values)
        )
        await self.session.execute(stmt)
