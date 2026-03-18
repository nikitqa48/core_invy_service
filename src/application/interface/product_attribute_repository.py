from abc import abstractmethod
from uuid import UUID

from application.dto.repository.product_attribute.query import CreateProductAttributeQuery
from application.interface.repository import IBaseRepository
from domain.entities.product_attribute import ProductAttributeEntity


class IProductAttributeRepository(IBaseRepository[ProductAttributeEntity]):

    @abstractmethod
    async def create_many(self, queries: list[CreateProductAttributeQuery]) -> list[ProductAttributeEntity]:
        ...

    @abstractmethod
    async def delete_by_product_id(self, product_id: UUID) -> None:
        ...
