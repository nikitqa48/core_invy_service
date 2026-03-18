from application.base_interactor import Interactor
from application.interactors.sales.get_today_sales.dto import (
    GetTodaySalesCommand,
    TodaySalesResultDTO,
)
from application.interface.sale_repository import ISaleRepository


class GetTodaySalesInteractor(Interactor):

    def __init__(self, sale_repository: ISaleRepository) -> None:
        self._sale_repo = sale_repository

    async def __call__(self, cmd: GetTodaySalesCommand) -> TodaySalesResultDTO:
        token = cmd.token_payload
        employee_id = None if token.permissions.can_view_others_ops else token.sub

        return await self._sale_repo.get_today_sales(
            store_id=token.store_id,
            employee_id=employee_id,
        )
