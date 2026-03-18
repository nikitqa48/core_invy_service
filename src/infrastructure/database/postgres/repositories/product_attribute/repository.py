from dataclasses import asdict
from uuid import UUID

from sqlalchemy import delete

from application.dto.repository.product_attribute.query import CreateProductAttributeQuery
from application.interface.product_attribute_repository import IProductAttributeRepository
from domain.entities.product_attribute import ProductAttributeEntity
from infrastructure.database.postgres.exceptions_converter import exception_mapper
from infrastructure.database.postgres.models.product_attribute import ProductAttribute
from infrastructure.database.postgres.repositories.base import BaseRepository


class ProductAttributeRepository(BaseRepository[ProductAttribute, ProductAttributeEntity], IProductAttributeRepository):

    model = ProductAttribute

    @exception_mapper
    async def create_many(self, queries: list[CreateProductAttributeQuery]) -> list[ProductAttributeEntity]:
        models = [ProductAttribute(**asdict(q)) for q in queries]
        self.session.add_all(models)
        return [self.converter.to_domain(m) for m in models]

    @exception_mapper
    async def delete_by_product_id(self, product_id: UUID) -> None:
        stmt = delete(ProductAttribute).where(ProductAttribute.product_id == product_id)
        await self.session.execute(stmt)
        await self.session.flush()
