from abc import abstractmethod
from uuid import UUID

from application.interface.repository import BaseRepository
from domain.entities.product import ProductEntity


class IProductRepository(BaseRepository[ProductEntity]):

    @abstractmethod
    async def get_by_org_id(self, org_id: UUID) -> list[ProductEntity]:
        ...
