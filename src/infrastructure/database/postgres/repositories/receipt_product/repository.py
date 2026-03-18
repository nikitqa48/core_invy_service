from dataclasses import asdict
from uuid import UUID

from sqlalchemy import select

from application.dto.repository.receipt_product.query import CreateReceiptProductQuery
from application.interface.receipt_product_repository import IReceiptProductRepository
from domain.entities.receipt_product import ReceiptProductEntity
from infrastructure.database.postgres.exceptions_converter import exception_mapper
from infrastructure.database.postgres.models.receipt_product import ReceiptProduct
from infrastructure.database.postgres.repositories.base import BaseRepository


class ReceiptProductRepository(
    BaseRepository[ReceiptProduct, ReceiptProductEntity],
    IReceiptProductRepository,
):

    model = ReceiptProduct

    @exception_mapper
    async def create_many(self, queries: list[CreateReceiptProductQuery]) -> list[ReceiptProductEntity]:
        models = [ReceiptProduct(**asdict(q)) for q in queries]
        self.session.add_all(models)
        await self.session.flush()
        return [self.converter.to_domain(m) for m in models]

    @exception_mapper
    async def get_by_receipt_id(self, receipt_id: UUID) -> list[ReceiptProductEntity]:
        stmt = select(ReceiptProduct).where(ReceiptProduct.receipt_id == receipt_id)
        result = await self.session.execute(stmt)
        return [self.converter.to_domain(m) for m in result.scalars().all()]
