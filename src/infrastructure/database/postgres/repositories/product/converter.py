from domain.entities.product import ProductEntity
from domain.enums import SaleType
from infrastructure.database.postgres.converters.base import BaseConverter
from infrastructure.database.postgres.models.product import Product


class ProductConverter(BaseConverter[Product, ProductEntity]):

    def to_domain(self, model: Product) -> ProductEntity:
        return ProductEntity(
            id=model.id,
            org_id=model.org_id,
            name=model.name,
            sku=model.sku,
            barcode=model.barcode,
            sale_type=SaleType(model.sale_type) if model.sale_type else None,
            image_url=model.image_url,
            is_active=model.is_active,
            created_at=model.created_at,
            updated_at=model.updated_at,
        )

    def to_model(self, domain: ProductEntity) -> Product:
        return Product(
            id=domain.id,
            org_id=domain.org_id,
            name=domain.name,
            sku=domain.sku,
            barcode=domain.barcode,
            sale_type=domain.sale_type.value if domain.sale_type else None,
            image_url=domain.image_url,
            is_active=domain.is_active,
            created_at=domain.created_at,
            updated_at=domain.updated_at,
        )
