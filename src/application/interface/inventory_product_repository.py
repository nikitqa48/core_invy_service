from abc import abstractmethod
from uuid import UUID

from application.dto.repository.inventory_product.query import CreateInventoryProductQuery
from application.interface.repository import IBaseRepository
from domain.entities.inventory_product import InventoryProductEntity


class IInventoryProductRepository(IBaseRepository[InventoryProductEntity]):

    @abstractmethod
    async def create_many(self, queries: list[CreateInventoryProductQuery]) -> list[InventoryProductEntity]:
        ...

    @abstractmethod
    async def get_by_inventory_id(self, inventory_id: UUID) -> list[InventoryProductEntity]:
        ...
