from application.base_interactor import Interactor
from application.interactors.products.get_products_list.dto import GetProductsListCommand
from application.interface.product_repository import IProductRepository
from domain.entities.product import ProductEntity


class GetProductListInteractor(Interactor):

    def __init__(self, product_repository: IProductRepository) -> None:
        self._products_repository = product_repository

    async def __call__(self, cmd: GetProductsListCommand) -> list[ProductEntity]:
        return await self._products_repository.get_list(cmd.pagination, cmd.search)
