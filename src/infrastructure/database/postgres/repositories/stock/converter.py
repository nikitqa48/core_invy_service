from domain.entities.stock import StockEntity
from infrastructure.database.postgres.converters.base import BaseConverter
from infrastructure.database.postgres.models.stock import Stock


class StockConverter(BaseConverter[Stock, StockEntity]):

    def to_domain(self, model: Stock) -> StockEntity:
        return StockEntity(
            id=model.id,
            org_id=model.org_id,
            store_id=model.store_id,
            name=model.name,
            is_default=model.is_default,
            is_active=model.is_active,
            created_at=model.created_at,
            updated_at=model.updated_at,
        )

    def to_model(self, domain: StockEntity) -> Stock:
        return Stock(
            id=domain.id,
            org_id=domain.org_id,
            store_id=domain.store_id,
            name=domain.name,
            is_default=domain.is_default,
            is_active=domain.is_active,
            created_at=domain.created_at,
            updated_at=domain.updated_at,
        )
