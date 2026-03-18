from abc import abstractmethod
from datetime import date
from uuid import UUID

from application.dto.repository.sale_return.query import CreateSaleReturnQuery
from application.interactors.returns.get_returns_list.dto import ReturnsListResultDTO
from application.interface.repository import IBaseRepository
from domain.entities.sale_return import SaleReturnEntity


class ISaleReturnRepository(IBaseRepository[SaleReturnEntity]):

    @abstractmethod
    async def create(self, query: CreateSaleReturnQuery) -> SaleReturnEntity:
        ...

    @abstractmethod
    async def get_list_filtered(
        self,
        org_id: UUID,
        store_id: UUID,
        employee_id: UUID | None = None,
        date_from: date | None = None,
        date_to: date | None = None,
        limit: int = 20,
        offset: int = 0,
    ) -> ReturnsListResultDTO:
        ...
