from application.base_interactor import Interactor
from application.exceptions import ObjectNotFoundException
from application.interactors.sales.get_sale_detail.dto import (
    GetSaleDetailCommand,
    SaleDetailDTO,
    SaleDetailProductDTO,
)
from application.interface.sale_product_repository import ISaleProductRepository
from application.interface.sale_repository import ISaleRepository


class GetSaleDetailInteractor(Interactor):

    def __init__(
        self,
        sale_repository: ISaleRepository,
        sale_product_repository: ISaleProductRepository,
    ) -> None:
        self._sale_repo = sale_repository
        self._sale_product_repo = sale_product_repository

    async def __call__(self, cmd: GetSaleDetailCommand) -> SaleDetailDTO:
        sale = await self._sale_repo.get_by_id(cmd.sale_id)
        if not sale:
            raise ObjectNotFoundException(
                fields={"id": str(cmd.sale_id)},
                message="Продажа не найдена",
            )

        sale_products = await self._sale_product_repo.get_by_sale_id(cmd.sale_id)

        return SaleDetailDTO(
            id=sale.id,
            org_id=sale.org_id,
            store_id=sale.store_id,
            employee_id=sale.employee_id,
            employee_name=sale.employee_name,
            payment_method=sale.payment_method.value if sale.payment_method else None,
            total_amount=sale.total_amount,
            total_discount=sale.total_discount,
            total_cost=sale.total_cost,
            total_profit=sale.total_profit,
            status=sale.status.value if sale.status else None,
            notes=sale.notes,
            created_at=sale.created_at,
            products=[
                SaleDetailProductDTO(
                    id=p.id,
                    product_id=p.product_id,
                    product_name=p.product_name,
                    sale_type=p.sale_type.value if p.sale_type else None,
                    quantity=p.quantity,
                    unit_price=p.unit_price,
                    discount_amount=p.discount_amount,
                    total_price=p.total_price,
                )
                for p in sale_products
            ],
        )
