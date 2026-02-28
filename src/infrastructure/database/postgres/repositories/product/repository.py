from sqlalchemy import select, or_

from application.common_query import PaginatingFields
from application.interface.product_repository import IProductRepository
from domain.entities.product import ProductEntity
from infrastructure.database.postgres.exceptions_converter import exception_mapper
from infrastructure.database.postgres.models.product import Product
from infrastructure.database.postgres.repositories.base import SQLAlchemyBaseRepository


class ProductRepository(SQLAlchemyBaseRepository[Product, ProductEntity], IProductRepository):

    model = Product

    @exception_mapper
    async def get_list(self, pagination: PaginatingFields, search: str | None = None) -> list[ProductEntity]:
        if not search:
            return await super().get_list(pagination)
        statement = (
            select(Product)
            .where(
                or_(
                    Product.name.ilike(search),
                    Product.sku.ilike(search),
                    Product.barcode.ilike(search),
                )
            )
            .offset(pagination.offset)
            .limit(pagination.limit)
        )
        result = await self.session.execute(statement)
        return [self.converter.to_domain(row) for row in result.scalars().all()]
