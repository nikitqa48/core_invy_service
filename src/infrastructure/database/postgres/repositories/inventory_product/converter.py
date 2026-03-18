from domain.entities.inventory_product import InventoryProductEntity
from infrastructure.database.postgres.converters.base import BaseConverter
from infrastructure.database.postgres.models.inventory_product import InventoryProduct


class InventoryProductConverter(BaseConverter[InventoryProduct, InventoryProductEntity]):

    def to_domain(self, model: InventoryProduct) -> InventoryProductEntity:
        return InventoryProductEntity(
            id=model.id,
            inventory_id=model.inventory_id,
            product_id=model.product_id,
            product_name=model.product_name,
            expected_quantity=model.expected_quantity,
            actual_quantity=model.actual_quantity,
            difference=model.difference,
            is_active=model.is_active,
            created_at=model.created_at,
            updated_at=model.updated_at,
        )

    def to_model(self, domain: InventoryProductEntity) -> InventoryProduct:
        return InventoryProduct(
            id=domain.id,
            inventory_id=domain.inventory_id,
            product_id=domain.product_id,
            product_name=domain.product_name,
            expected_quantity=domain.expected_quantity,
            actual_quantity=domain.actual_quantity,
            difference=domain.difference,
            is_active=domain.is_active,
            created_at=domain.created_at,
            updated_at=domain.updated_at,
        )
