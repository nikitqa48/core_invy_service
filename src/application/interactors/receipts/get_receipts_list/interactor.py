from application.base_interactor import Interactor
from application.interactors.receipts.get_receipts_list.dto import (
    GetReceiptsListCommand,
    ReceiptsListResultDTO,
)
from application.interface.receipt_repository import IReceiptRepository


class GetReceiptsListInteractor(Interactor):

    def __init__(self, receipt_repository: IReceiptRepository) -> None:
        self._receipt_repo = receipt_repository

    async def __call__(self, cmd: GetReceiptsListCommand) -> ReceiptsListResultDTO:
        token = cmd.token_payload
        store_id = cmd.store_id or token.store_id

        return await self._receipt_repo.get_list_filtered(
            org_id=token.org_id,
            store_id=store_id,
            supplier_id=cmd.supplier_id,
            status=cmd.status,
            date_from=cmd.date_from,
            date_to=cmd.date_to,
            limit=cmd.limit,
            offset=cmd.offset,
        )
