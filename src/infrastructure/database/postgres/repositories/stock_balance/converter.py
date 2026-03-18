from domain.entities.stock_balance import StockBalanceEntity
from infrastructure.database.postgres.converters.base import BaseConverter
from infrastructure.database.postgres.models.stock_balance import StockBalance


class StockBalanceConverter(BaseConverter[StockBalance, StockBalanceEntity]):

    def to_domain(self, model: StockBalance) -> StockBalanceEntity:
        return StockBalanceEntity(
            id=model.id,
            org_id=model.org_id,
            store_id=model.store_id,
            stock_id=model.stock_id,
            product_id=model.product_id,
            quantity=model.quantity,
            is_active=model.is_active,
            created_at=model.created_at,
            updated_at=model.updated_at,
        )

    def to_model(self, domain: StockBalanceEntity) -> StockBalance:
        return StockBalance(
            id=domain.id,
            org_id=domain.org_id,
            store_id=domain.store_id,
            stock_id=domain.stock_id,
            product_id=domain.product_id,
            quantity=domain.quantity,
            is_active=domain.is_active,
            created_at=domain.created_at,
            updated_at=domain.updated_at,
        )
