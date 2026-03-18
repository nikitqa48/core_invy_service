from application.base_interactor import Interactor
from application.exceptions import ObjectNotFoundException
from application.interactors.products.get_product_detail.dto import (
    GetProductDetailCommand,
    ProductDetailDTO,
)
from application.interface.product_repository import IProductRepository


class GetProductDetailInteractor(Interactor):

    def __init__(self, product_repository: IProductRepository) -> None:
        self._product_repository = product_repository

    async def __call__(self, cmd: GetProductDetailCommand) -> ProductDetailDTO:
        result = await self._product_repository.get_detail(
            product_id=cmd.product_id,
            org_id=cmd.token_payload.org_id,
            store_id=cmd.token_payload.store_id,
        )

        if not result:
            raise ObjectNotFoundException(
                fields={"id": str(cmd.product_id)},
                message="Товар не найден",
            )

        return result
