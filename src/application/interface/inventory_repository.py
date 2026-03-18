from abc import abstractmethod
from datetime import date
from uuid import UUID

from application.dto.repository.inventory.query import CreateInventoryQuery
from application.interactors.inventory.get_inventories_list.dto import InventoriesListResultDTO
from application.interface.repository import IBaseRepository
from domain.entities.inventory import InventoryEntity


class IInventoryRepository(IBaseRepository[InventoryEntity]):

    @abstractmethod
    async def create(self, query: CreateInventoryQuery) -> InventoryEntity:
        ...

    @abstractmethod
    async def get_list_filtered(
        self,
        org_id: UUID,
        store_id: UUID,
        status: str | None = None,
        date_from: date | None = None,
        date_to: date | None = None,
        limit: int = 20,
        offset: int = 0,
    ) -> InventoriesListResultDTO:
        ...
