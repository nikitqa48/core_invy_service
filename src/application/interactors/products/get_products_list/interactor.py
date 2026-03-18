from application.base_interactor import Interactor
from application.interactors.products.get_products_list.dto import GetProductsListCommand, ProductListResultDTO
from application.interface.product_repository import IProductRepository


class GetProductListInteractor(Interactor):

    def __init__(self, product_repository: IProductRepository) -> None:
        self._products_repository = product_repository

    async def __call__(self, cmd: GetProductsListCommand) -> ProductListResultDTO:
        return await self._products_repository.get_list_with_details(
            store_id=cmd.token_payload.store_id,
            pagination=cmd.pagination,
            search=cmd.search,
        )
