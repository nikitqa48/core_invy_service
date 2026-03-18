from domain.entities.stock_movement import StockMovementEntity
from domain.enums import StockMovementType
from infrastructure.database.postgres.converters.base import BaseConverter
from infrastructure.database.postgres.models.stock_movement import StockMovement


class StockMovementConverter(BaseConverter[StockMovement, StockMovementEntity]):

    def to_domain(self, model: StockMovement) -> StockMovementEntity:
        return StockMovementEntity(
            id=model.id,
            org_id=model.org_id,
            store_id=model.store_id,
            stock_id=model.stock_id,
            product_id=model.product_id,
            type=StockMovementType(model.type) if model.type else None,
            quantity=model.quantity,
            reference_id=model.reference_id,
            is_active=model.is_active,
            created_at=model.created_at,
            updated_at=model.updated_at,
        )

    def to_model(self, domain: StockMovementEntity) -> StockMovement:
        return StockMovement(
            id=domain.id,
            org_id=domain.org_id,
            store_id=domain.store_id,
            stock_id=domain.stock_id,
            product_id=domain.product_id,
            type=domain.type.value if domain.type else None,
            quantity=domain.quantity,
            reference_id=domain.reference_id,
            is_active=domain.is_active,
            created_at=domain.created_at,
            updated_at=domain.updated_at,
        )
