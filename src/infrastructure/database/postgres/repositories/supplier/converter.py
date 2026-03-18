from domain.entities.supplier import SupplierEntity
from infrastructure.database.postgres.converters.base import BaseConverter
from infrastructure.database.postgres.models.supplier import Supplier


class SupplierConverter(BaseConverter[Supplier, SupplierEntity]):

    def to_domain(self, model: Supplier) -> SupplierEntity:
        return SupplierEntity(
            id=model.id,
            org_id=model.org_id,
            name=model.name,
            phone=model.phone,
            email=model.email,
            company=model.company,
            notes=model.notes,
            is_active=model.is_active,
            created_at=model.created_at,
            updated_at=model.updated_at,
        )

    def to_model(self, domain: SupplierEntity) -> Supplier:
        return Supplier(
            id=domain.id,
            org_id=domain.org_id,
            name=domain.name,
            phone=domain.phone,
            email=domain.email,
            company=domain.company,
            notes=domain.notes,
            is_active=domain.is_active,
            created_at=domain.created_at,
            updated_at=domain.updated_at,
        )
