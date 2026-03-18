from abc import abstractmethod
from uuid import UUID

from application.dto.repository.sale_product.query import CreateSaleProductQuery
from application.interface.repository import IBaseRepository
from domain.entities.sale_product import SaleProductEntity


class ISaleProductRepository(IBaseRepository[SaleProductEntity]):

    @abstractmethod
    async def create_many(self, queries: list[CreateSaleProductQuery]) -> list[SaleProductEntity]:
        ...

    @abstractmethod
    async def get_by_sale_id(self, sale_id: UUID) -> list[SaleProductEntity]:
        ...
