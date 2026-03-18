from abc import abstractmethod
from uuid import UUID

from application.interface.repository import IBaseRepository
from domain.entities.stock import StockEntity


class IStockRepository(IBaseRepository[StockEntity]):

    @abstractmethod
    async def get_default_by_store_id(self, store_id: UUID) -> StockEntity | None:
        ...
