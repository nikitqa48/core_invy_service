from domain.entities.sale_return import SaleReturnEntity
from domain.enums import RefundMethod
from infrastructure.database.postgres.converters.base import BaseConverter
from infrastructure.database.postgres.models.sale_return import SaleReturn


class SaleReturnConverter(BaseConverter[SaleReturn, SaleReturnEntity]):

    def to_domain(self, model: SaleReturn) -> SaleReturnEntity:
        return SaleReturnEntity(
            id=model.id,
            org_id=model.org_id,
            store_id=model.store_id,
            sale_id=model.sale_id,
            employee_id=model.employee_id,
            reason=model.reason,
            refund_method=RefundMethod(model.refund_method) if model.refund_method else None,
            total_amount=model.total_amount,
            created_at=model.created_at,
        )

    def to_model(self, domain: SaleReturnEntity) -> SaleReturn:
        return SaleReturn(
            id=domain.id,
            org_id=domain.org_id,
            store_id=domain.store_id,
            sale_id=domain.sale_id,
            employee_id=domain.employee_id,
            reason=domain.reason,
            refund_method=domain.refund_method.value if domain.refund_method else None,
            total_amount=domain.total_amount,
            created_at=domain.created_at,
        )
