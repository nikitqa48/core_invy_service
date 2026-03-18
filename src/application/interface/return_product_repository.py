from abc import abstractmethod
from uuid import UUID

from application.dto.repository.return_product.query import CreateReturnProductQuery
from application.interface.repository import IBaseRepository
from domain.entities.return_product import ReturnProductEntity


class IReturnProductRepository(IBaseRepository[ReturnProductEntity]):

    @abstractmethod
    async def create_many(self, queries: list[CreateReturnProductQuery]) -> list[ReturnProductEntity]:
        ...

    @abstractmethod
    async def get_by_return_id(self, return_id: UUID) -> list[ReturnProductEntity]:
        ...
