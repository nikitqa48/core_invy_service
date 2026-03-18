from domain.entities.return_product import ReturnProductEntity
from infrastructure.database.postgres.converters.base import BaseConverter
from infrastructure.database.postgres.models.return_product import ReturnProduct


class ReturnProductConverter(BaseConverter[ReturnProduct, ReturnProductEntity]):

    def to_domain(self, model: ReturnProduct) -> ReturnProductEntity:
        return ReturnProductEntity(
            id=model.id,
            return_id=model.return_id,
            sale_product_id=model.sale_product_id,
            product_id=model.product_id,
            product_name=model.product_name,
            quantity=model.quantity,
            unit_price=model.unit_price,
            total_price=model.total_price,
        )

    def to_model(self, domain: ReturnProductEntity) -> ReturnProduct:
        return ReturnProduct(
            id=domain.id,
            return_id=domain.return_id,
            sale_product_id=domain.sale_product_id,
            product_id=domain.product_id,
            product_name=domain.product_name,
            quantity=domain.quantity,
            unit_price=domain.unit_price,
            total_price=domain.total_price,
        )
