from dataclasses import asdict

from application.dto.repository.stock_movement.query import CreateStockMovementQuery
from application.interface.stock_movement_repository import IStockMovementRepository
from domain.entities.stock_movement import StockMovementEntity
from infrastructure.database.postgres.exceptions_converter import exception_mapper
from infrastructure.database.postgres.models.stock_movement import StockMovement
from infrastructure.database.postgres.repositories.base import BaseRepository


class StockMovementRepository(
    BaseRepository[StockMovement, StockMovementEntity],
    IStockMovementRepository,
):

    model = StockMovement

    @exception_mapper
    async def create(self, query: CreateStockMovementQuery) -> StockMovementEntity:
        model = StockMovement(**asdict(query))
        self.session.add(model)
        await self.session.flush()
        return self.converter.to_domain(model)

    @exception_mapper
    async def create_many(self, queries: list[CreateStockMovementQuery]) -> list[StockMovementEntity]:
        models = [StockMovement(**asdict(q)) for q in queries]
        self.session.add_all(models)
        await self.session.flush()
        return [self.converter.to_domain(m) for m in models]
