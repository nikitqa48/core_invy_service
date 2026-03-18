from application.base_interactor import Interactor
from application.exceptions import ObjectNotFoundException
from application.interactors.returns.get_return_detail.dto import (
    GetReturnDetailCommand,
    ReturnDetailDTO,
    ReturnDetailProductDTO,
)
from application.interface.return_product_repository import IReturnProductRepository
from application.interface.sale_return_repository import ISaleReturnRepository


class GetReturnDetailInteractor(Interactor):

    def __init__(
        self,
        sale_return_repository: ISaleReturnRepository,
        return_product_repository: IReturnProductRepository,
    ) -> None:
        self._return_repo = sale_return_repository
        self._return_product_repo = return_product_repository

    async def __call__(self, cmd: GetReturnDetailCommand) -> ReturnDetailDTO:
        sale_return = await self._return_repo.get_by_id(cmd.return_id)
        if not sale_return:
            raise ObjectNotFoundException(
                fields={"id": str(cmd.return_id)},
                message="Возврат не найден",
            )

        return_products = await self._return_product_repo.get_by_return_id(
            cmd.return_id,
        )

        return ReturnDetailDTO(
            id=sale_return.id,
            org_id=sale_return.org_id,
            store_id=sale_return.store_id,
            sale_id=sale_return.sale_id,
            employee_id=sale_return.employee_id,
            reason=sale_return.reason,
            refund_method=sale_return.refund_method.value if sale_return.refund_method else None,
            total_amount=sale_return.total_amount,
            created_at=sale_return.created_at,
            products=[
                ReturnDetailProductDTO(
                    id=p.id,
                    sale_product_id=p.sale_product_id,
                    product_id=p.product_id,
                    product_name=p.product_name,
                    quantity=p.quantity,
                    unit_price=p.unit_price,
                    total_price=p.total_price,
                )
                for p in return_products
            ],
        )
