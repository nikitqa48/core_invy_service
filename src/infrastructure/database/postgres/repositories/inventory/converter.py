from domain.entities.inventory import InventoryEntity
from domain.enums import InventoryStatus
from infrastructure.database.postgres.converters.base import BaseConverter
from infrastructure.database.postgres.models.inventory import Inventory


class InventoryConverter(BaseConverter[Inventory, InventoryEntity]):

    def to_domain(self, model: Inventory) -> InventoryEntity:
        return InventoryEntity(
            id=model.id,
            org_id=model.org_id,
            store_id=model.store_id,
            stock_id=model.stock_id,
            employee_id=model.employee_id,
            inventory_date=model.inventory_date,
            notes=model.notes,
            total_checked=model.total_checked,
            total_matched=model.total_matched,
            total_discrepancy=model.total_discrepancy,
            shortage_amount=model.shortage_amount,
            surplus_amount=model.surplus_amount,
            status=InventoryStatus(model.status) if model.status else None,
            is_active=model.is_active,
            created_at=model.created_at,
            updated_at=model.updated_at,
        )

    def to_model(self, domain: InventoryEntity) -> Inventory:
        return Inventory(
            id=domain.id,
            org_id=domain.org_id,
            store_id=domain.store_id,
            stock_id=domain.stock_id,
            employee_id=domain.employee_id,
            inventory_date=domain.inventory_date,
            notes=domain.notes,
            total_checked=domain.total_checked,
            total_matched=domain.total_matched,
            total_discrepancy=domain.total_discrepancy,
            shortage_amount=domain.shortage_amount,
            surplus_amount=domain.surplus_amount,
            status=domain.status.value if domain.status else None,
            is_active=domain.is_active,
            created_at=domain.created_at,
            updated_at=domain.updated_at,
        )
