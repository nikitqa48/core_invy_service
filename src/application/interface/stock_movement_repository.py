from abc import abstractmethod

from application.dto.repository.stock_movement.query import CreateStockMovementQuery
from application.interface.repository import IBaseRepository
from domain.entities.stock_movement import StockMovementEntity


class IStockMovementRepository(IBaseRepository[StockMovementEntity]):

    @abstractmethod
    async def create(self, query: CreateStockMovementQuery) -> StockMovementEntity:
        ...

    @abstractmethod
    async def create_many(self, queries: list[CreateStockMovementQuery]) -> list[StockMovementEntity]:
        ...
