from abc import abstractmethod
from uuid import UUID

from application.common_query import PaginatingFields
from application.dto.repository.product.query import CreateProductQuery
from application.interactors.products.get_product_detail.dto import ProductDetailDTO
from application.interactors.products.get_products_list.dto import ProductListResultDTO
from application.interface.repository import IBaseRepository
from domain.entities.product import ProductEntity


class IProductRepository(IBaseRepository[ProductEntity]):

    @abstractmethod
    async def create(self, query: CreateProductQuery) -> ProductEntity:
        ...

    @abstractmethod
    async def get_by_ids(self, product_ids: list[UUID]) -> list[ProductEntity]:
        ...

    @abstractmethod
    async def get_list_with_details(
        self,
        store_id: UUID,
        pagination: PaginatingFields,
        search: str | None = None,
    ) -> ProductListResultDTO:
        ...

    @abstractmethod
    async def clear_image(self, product_id: UUID) -> None:
        ...

    @abstractmethod
    async def get_detail(
        self,
        product_id: UUID,
        org_id: UUID,
        store_id: UUID,
    ) -> ProductDetailDTO | None:
        ...
