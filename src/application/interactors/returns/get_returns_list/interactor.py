from application.base_interactor import Interactor
from application.interactors.returns.get_returns_list.dto import (
    GetReturnsListCommand,
    ReturnsListResultDTO,
)
from application.interface.sale_return_repository import ISaleReturnRepository


class GetReturnsListInteractor(Interactor):

    def __init__(self, sale_return_repository: ISaleReturnRepository) -> None:
        self._return_repo = sale_return_repository

    async def __call__(self, cmd: GetReturnsListCommand) -> ReturnsListResultDTO:
        token = cmd.token_payload
        store_id = cmd.store_id or token.store_id

        return await self._return_repo.get_list_filtered(
            org_id=token.org_id,
            store_id=store_id,
            employee_id=cmd.employee_id,
            date_from=cmd.date_from,
            date_to=cmd.date_to,
            limit=cmd.limit,
            offset=cmd.offset,
        )
