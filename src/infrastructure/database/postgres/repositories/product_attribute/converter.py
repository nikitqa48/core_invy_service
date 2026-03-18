from domain.entities.product_attribute import ProductAttributeEntity
from infrastructure.database.postgres.converters.base import BaseConverter
from infrastructure.database.postgres.models.product_attribute import ProductAttribute


class ProductAttributeConverter(BaseConverter[ProductAttribute, ProductAttributeEntity]):

    def to_domain(self, model: ProductAttribute) -> ProductAttributeEntity:
        return ProductAttributeEntity(
            id=model.id,
            product_id=model.product_id,
            key=model.key,
            value=model.value,
        )

    def to_model(self, domain: ProductAttributeEntity) -> ProductAttribute:
        return ProductAttribute(
            id=domain.id,
            product_id=domain.product_id,
            key=domain.key,
            value=domain.value,
        )
