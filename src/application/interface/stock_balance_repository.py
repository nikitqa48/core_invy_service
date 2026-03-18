from abc import abstractmethod
from uuid import UUID

from application.dto.repository.stock_balance.query import CreateStockBalanceQuery
from application.interface.repository import IBaseRepository
from domain.entities.stock_balance import StockBalanceEntity


class IStockBalanceRepository(IBaseRepository[StockBalanceEntity]):

    @abstractmethod
    async def create(self, query: CreateStockBalanceQuery) -> StockBalanceEntity:
        ...

    @abstractmethod
    async def get_balance(
        self, product_id: UUID, store_id: UUID, stock_id: UUID,
    ) -> StockBalanceEntity | None:
        """Получить запись остатка или None."""
        ...

    @abstractmethod
    async def update_quantity(self, balance_id: UUID, quantity: int) -> None:
        """Обновить количество существующей записи."""
        ...
