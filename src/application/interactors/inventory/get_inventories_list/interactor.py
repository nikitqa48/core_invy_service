from application.base_interactor import Interactor
from application.interactors.inventory.get_inventories_list.dto import (
    GetInventoriesListCommand,
    InventoriesListResultDTO,
)
from application.interface.inventory_repository import IInventoryRepository


class GetInventoriesListInteractor(Interactor):

    def __init__(self, inventory_repository: IInventoryRepository) -> None:
        self._inventory_repo = inventory_repository

    async def __call__(self, cmd: GetInventoriesListCommand) -> InventoriesListResultDTO:
        token = cmd.token_payload
        store_id = cmd.store_id or token.store_id

        return await self._inventory_repo.get_list_filtered(
            org_id=token.org_id,
            store_id=store_id,
            status=cmd.status,
            date_from=cmd.date_from,
            date_to=cmd.date_to,
            limit=cmd.limit,
            offset=cmd.offset,
        )
