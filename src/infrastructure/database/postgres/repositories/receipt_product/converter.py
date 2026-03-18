from domain.entities.receipt_product import ReceiptProductEntity
from infrastructure.database.postgres.converters.base import BaseConverter
from infrastructure.database.postgres.models.receipt_product import ReceiptProduct


class ReceiptProductConverter(BaseConverter[ReceiptProduct, ReceiptProductEntity]):

    def to_domain(self, model: ReceiptProduct) -> ReceiptProductEntity:
        return ReceiptProductEntity(
            id=model.id,
            receipt_id=model.receipt_id,
            product_id=model.product_id,
            product_name=model.product_name,
            quantity=model.quantity,
            purchase_price=model.purchase_price,
            total_price=model.total_price,
        )

    def to_model(self, domain: ReceiptProductEntity) -> ReceiptProduct:
        return ReceiptProduct(
            id=domain.id,
            receipt_id=domain.receipt_id,
            product_id=domain.product_id,
            product_name=domain.product_name,
            quantity=domain.quantity,
            purchase_price=domain.purchase_price,
            total_price=domain.total_price,
        )
