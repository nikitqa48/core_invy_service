from uuid import UUID

from sqlalchemy import select

from application.interface.stock_repository import IStockRepository
from domain.entities.stock import StockEntity
from infrastructure.database.postgres.exceptions_converter import exception_mapper
from infrastructure.database.postgres.models.stock import Stock
from infrastructure.database.postgres.repositories.base import BaseRepository


class StockRepository(BaseRepository[Stock, StockEntity], IStockRepository):

    model = Stock

    @exception_mapper
    async def get_default_by_store_id(self, store_id: UUID) -> StockEntity | None:
        statement = select(Stock).where(
            Stock.store_id == store_id,
            Stock.is_default == True,
            Stock.is_active == True,
        )
        result = (await self.session.execute(statement)).scalar_one_or_none()
        return self.converter.to_domain(result) if result else None
