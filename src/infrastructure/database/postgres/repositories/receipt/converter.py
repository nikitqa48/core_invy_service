from domain.entities.receipt import ReceiptEntity
from domain.enums import ReceiptStatus
from infrastructure.database.postgres.converters.base import BaseConverter
from infrastructure.database.postgres.models.receipt import Receipt


class ReceiptConverter(BaseConverter[Receipt, ReceiptEntity]):

    def to_domain(self, model: Receipt) -> ReceiptEntity:
        return ReceiptEntity(
            id=model.id,
            org_id=model.org_id,
            store_id=model.store_id,
            stock_id=model.stock_id,
            supplier_id=model.supplier_id,
            receipt_date=model.receipt_date,
            invoice_number=model.invoice_number,
            notes=model.notes,
            employee_id=model.employee_id,
            employee_name=model.employee_name,
            status=ReceiptStatus(model.status) if model.status else None,
            total_products=model.total_products,
            total_amount=model.total_amount,
            created_at=model.created_at,
        )

    def to_model(self, domain: ReceiptEntity) -> Receipt:
        return Receipt(
            id=domain.id,
            org_id=domain.org_id,
            store_id=domain.store_id,
            stock_id=domain.stock_id,
            supplier_id=domain.supplier_id,
            receipt_date=domain.receipt_date,
            invoice_number=domain.invoice_number,
            notes=domain.notes,
            employee_id=domain.employee_id,
            employee_name=domain.employee_name,
            status=domain.status.value if domain.status else None,
            total_products=domain.total_products,
            total_amount=domain.total_amount,
            created_at=domain.created_at,
        )
