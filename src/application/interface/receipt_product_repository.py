from abc import abstractmethod
from uuid import UUID

from application.dto.repository.receipt_product.query import CreateReceiptProductQuery
from application.interface.repository import IBaseRepository
from domain.entities.receipt_product import ReceiptProductEntity


class IReceiptProductRepository(IBaseRepository[ReceiptProductEntity]):

    @abstractmethod
    async def create_many(self, queries: list[CreateReceiptProductQuery]) -> list[ReceiptProductEntity]:
        ...

    @abstractmethod
    async def get_by_receipt_id(self, receipt_id: UUID) -> list[ReceiptProductEntity]:
        ...
