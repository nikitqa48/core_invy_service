from domain.entities.sale_product import SaleProductEntity
from domain.enums import SaleType
from infrastructure.database.postgres.converters.base import BaseConverter
from infrastructure.database.postgres.models.sale_product import SaleProduct


class SaleProductConverter(BaseConverter[SaleProduct, SaleProductEntity]):

    def to_domain(self, model: SaleProduct) -> SaleProductEntity:
        return SaleProductEntity(
            id=model.id,
            sale_id=model.sale_id,
            product_id=model.product_id,
            product_name=model.product_name,
            sale_type=SaleType(model.sale_type) if model.sale_type else None,
            quantity=model.quantity,
            unit_price=model.unit_price,
            discount_amount=model.discount_amount,
            total_price=model.total_price,
            purchase_price=model.purchase_price,
            profit=model.profit,
            returned_quantity=model.returned_quantity,
            is_active=model.is_active,
            created_at=model.created_at,
            updated_at=model.updated_at,
        )

    def to_model(self, domain: SaleProductEntity) -> SaleProduct:
        return SaleProduct(
            id=domain.id,
            sale_id=domain.sale_id,
            product_id=domain.product_id,
            product_name=domain.product_name,
            sale_type=domain.sale_type.value if domain.sale_type else None,
            quantity=domain.quantity,
            unit_price=domain.unit_price,
            discount_amount=domain.discount_amount,
            total_price=domain.total_price,
            purchase_price=domain.purchase_price,
            profit=domain.profit,
            returned_quantity=domain.returned_quantity,
            is_active=domain.is_active,
            created_at=domain.created_at,
            updated_at=domain.updated_at,
        )
