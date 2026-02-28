from dishka import Provider, Scope, provide
from sqlalchemy.ext.asyncio import AsyncSession

from application.interface.product_repository import IProductRepository
from infrastructure.database.postgres.repositories.product.converter import ProductConverter
from infrastructure.database.postgres.repositories.product.repository import ProductRepository


class RepositoryProvider(Provider):
    scope = Scope.REQUEST

    @provide(provides=ProductConverter)
    def provide_product_converter(self) -> ProductConverter:
        return ProductConverter()

    @provide(provides=IProductRepository)
    def provide_product_repository(
        self, session: AsyncSession, converter: ProductConverter,
    ) -> ProductRepository:
        return ProductRepository(session=session, converter=converter)
