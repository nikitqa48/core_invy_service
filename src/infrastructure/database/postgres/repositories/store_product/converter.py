from domain.entities.store_product import StoreProductEntity
from infrastructure.database.postgres.converters.base import BaseConverter
from infrastructure.database.postgres.models.store_product import StoreProduct


class StoreProductConverter(BaseConverter[StoreProduct, StoreProductEntity]):

    def to_domain(self, model: StoreProduct) -> StoreProductEntity:
        return StoreProductEntity(
            id=model.id,
            store_id=model.store_id,
            product_id=model.product_id,
            sell_price=model.sell_price,
            min_stock=model.min_stock,
            is_active=model.is_active,
            created_at=model.created_at,
            updated_at=model.updated_at,
        )

    def to_model(self, domain: StoreProductEntity) -> StoreProduct:
        return StoreProduct(
            id=domain.id,
            store_id=domain.store_id,
            product_id=domain.product_id,
            sell_price=domain.sell_price,
            min_stock=domain.min_stock,
            is_active=domain.is_active,
            created_at=domain.created_at,
            updated_at=domain.updated_at,
        )
