from application.base_interactor import Interactor
from application.interactors.sales.get_sales_list.dto import (
    GetSalesListCommand,
    SalesListResultDTO,
)
from application.interface.sale_repository import ISaleRepository


class GetSalesListInteractor(Interactor):

    def __init__(self, sale_repository: ISaleRepository) -> None:
        self._sale_repo = sale_repository

    async def __call__(self, cmd: GetSalesListCommand) -> SalesListResultDTO:
        token = cmd.token_payload
        store_id = cmd.store_id or token.store_id

        if token.permissions.can_view_others_ops:
            employee_id = cmd.employee_id
        else:
            employee_id = token.sub

        return await self._sale_repo.get_list_filtered(
            org_id=token.org_id,
            store_id=store_id,
            employee_id=employee_id,
            payment_method=cmd.payment_method,
            status=cmd.status,
            date_from=cmd.date_from,
            date_to=cmd.date_to,
            limit=cmd.limit,
            offset=cmd.offset,
        )
