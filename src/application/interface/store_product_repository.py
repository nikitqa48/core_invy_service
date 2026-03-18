from abc import abstractmethod
from uuid import UUID

from application.dto.repository.store_product.query import CreateStoreProductQuery, UpdateStoreProductQuery
from application.interface.repository import IBaseRepository
from domain.entities.store_product import StoreProductEntity


class IStoreProductRepository(IBaseRepository[StoreProductEntity]):

    @abstractmethod
    async def create(self, query: CreateStoreProductQuery) -> StoreProductEntity:
        ...

    @abstractmethod
    async def update_by_store_and_product(
        self, store_id: UUID, product_id: UUID, query: UpdateStoreProductQuery,
    ) -> None:
        ...
