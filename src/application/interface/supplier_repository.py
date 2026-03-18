from abc import abstractmethod
from uuid import UUID

from application.dto.repository.supplier.query import CreateSupplierQuery
from application.interface.repository import IBaseRepository
from domain.entities.supplier import SupplierEntity


class ISupplierRepository(IBaseRepository[SupplierEntity]):

    @abstractmethod
    async def get_by_org_id(self, org_id: UUID) -> list[SupplierEntity]:
        ...

    @abstractmethod
    async def create(self, query: CreateSupplierQuery) -> SupplierEntity:
        ...
