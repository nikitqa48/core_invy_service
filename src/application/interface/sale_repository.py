from abc import abstractmethod
from datetime import date
from uuid import UUID

from application.dto.repository.sale.query import CreateSaleQuery
from application.interactors.sales.get_sales_list.dto import SalesListResultDTO
from application.interactors.sales.get_sales_report.dto import SalesReportResultDTO
from application.interactors.sales.get_today_sales.dto import TodaySalesResultDTO
from application.interface.repository import IBaseRepository
from domain.entities.sale import SaleEntity


class ISaleRepository(IBaseRepository[SaleEntity]):

    @abstractmethod
    async def create(self, query: CreateSaleQuery) -> SaleEntity:
        ...

    @abstractmethod
    async def get_today_sales(
        self, store_id: UUID, employee_id: UUID | None,
    ) -> TodaySalesResultDTO:
        ...

    @abstractmethod
    async def get_list_filtered(
        self,
        org_id: UUID,
        store_id: UUID,
        employee_id: UUID | None = None,
        payment_method: str | None = None,
        status: str | None = None,
        date_from: date | None = None,
        date_to: date | None = None,
        limit: int = 20,
        offset: int = 0,
    ) -> SalesListResultDTO:
        ...

    @abstractmethod
    async def get_sales_report(
        self,
        org_id: UUID,
        store_id: UUID,
        date_from: date,
        date_to: date,
    ) -> SalesReportResultDTO:
        ...
