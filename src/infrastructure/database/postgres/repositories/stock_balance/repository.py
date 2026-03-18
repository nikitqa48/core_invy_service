from dataclasses import asdict
from uuid import UUID

from sqlalchemy import select

from application.dto.repository.stock_balance.query import CreateStockBalanceQuery
from application.interface.stock_balance_repository import IStockBalanceRepository
from domain.entities.stock_balance import StockBalanceEntity
from infrastructure.database.postgres.exceptions_converter import exception_mapper
from infrastructure.database.postgres.models.stock_balance import StockBalance
from infrastructure.database.postgres.repositories.base import BaseRepository


class StockBalanceRepository(BaseRepository[StockBalance, StockBalanceEntity], IStockBalanceRepository):

    model = StockBalance

    @exception_mapper
    async def create(self, query: CreateStockBalanceQuery) -> StockBalanceEntity:
        model = StockBalance(**asdict(query))
        self.session.add(model)
        await self.session.flush()
        return self.converter.to_domain(model)

    @exception_mapper
    async def get_balance(
        self, product_id: UUID, store_id: UUID, stock_id: UUID,
    ) -> StockBalanceEntity | None:
        """Получить запись остатка или None."""
        stmt = select(StockBalance).where(
            StockBalance.product_id == product_id,
            StockBalance.store_id == store_id,
            StockBalance.stock_id == stock_id,
        )
        result = await self.session.execute(stmt)
        model = result.scalar_one_or_none()
        return self.converter.to_domain(model) if model else None

    @exception_mapper
    async def update_quantity(self, balance_id: UUID, quantity: int) -> None:
        """Обновить количество существующей записи."""
        model = await self.session.get(StockBalance, balance_id)
        model.quantity = quantity
        await self.session.flush()
