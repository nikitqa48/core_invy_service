from domain.entities.sale import SaleEntity
from domain.enums import PaymentMethod, SaleStatus
from infrastructure.database.postgres.converters.base import BaseConverter
from infrastructure.database.postgres.models.sale import Sale


class SaleConverter(BaseConverter[Sale, SaleEntity]):

    def to_domain(self, model: Sale) -> SaleEntity:
        return SaleEntity(
            id=model.id,
            org_id=model.org_id,
            store_id=model.store_id,
            employee_id=model.employee_id,
            employee_name=model.employee_name,
            payment_method=PaymentMethod(model.payment_method) if model.payment_method else None,
            total_amount=model.total_amount,
            total_discount=model.total_discount,
            total_cost=model.total_cost,
            total_profit=model.total_profit,
            status=SaleStatus(model.status) if model.status else None,
            notes=model.notes,
            is_active=model.is_active,
            created_at=model.created_at,
            updated_at=model.updated_at,
        )

    def to_model(self, domain: SaleEntity) -> Sale:
        return Sale(
            id=domain.id,
            org_id=domain.org_id,
            store_id=domain.store_id,
            employee_id=domain.employee_id,
            employee_name=domain.employee_name,
            payment_method=domain.payment_method.value if domain.payment_method else None,
            total_amount=domain.total_amount,
            total_discount=domain.total_discount,
            total_cost=domain.total_cost,
            total_profit=domain.total_profit,
            status=domain.status.value if domain.status else None,
            notes=domain.notes,
            is_active=domain.is_active,
            created_at=domain.created_at,
            updated_at=domain.updated_at,
        )
