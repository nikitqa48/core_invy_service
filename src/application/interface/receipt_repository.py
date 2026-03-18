from abc import abstractmethod
from datetime import date
from uuid import UUID

from application.dto.repository.receipt.query import CreateReceiptQuery
from application.interactors.receipts.get_receipts_list.dto import ReceiptsListResultDTO
from application.interface.repository import IBaseRepository
from domain.entities.receipt import ReceiptEntity


class IReceiptRepository(IBaseRepository[ReceiptEntity]):

    @abstractmethod
    async def create(self, query: CreateReceiptQuery) -> ReceiptEntity:
        ...

    @abstractmethod
    async def get_list_filtered(
        self,
        org_id: UUID,
        store_id: UUID,
        supplier_id: UUID | None = None,
        status: str | None = None,
        date_from: date | None = None,
        date_to: date | None = None,
        limit: int = 20,
        offset: int = 0,
    ) -> ReceiptsListResultDTO:
        ...
