from collections import OrderedDict
from dataclasses import asdict
from datetime import date, datetime, timedelta, timezone
from decimal import Decimal
from uuid import UUID

from sqlalchemy import func, select

from application.dto.repository.receipt.query import CreateReceiptQuery
from application.interactors.receipts.get_receipts_list.dto import (
    ReceiptsListGroupDTO,
    ReceiptsListItemDTO,
    ReceiptsListResultDTO,
)
from application.interface.receipt_repository import IReceiptRepository
from domain.entities.receipt import ReceiptEntity
from infrastructure.database.postgres.exceptions_converter import exception_mapper
from infrastructure.database.postgres.models.receipt import Receipt
from infrastructure.database.postgres.repositories.base import BaseRepository


class ReceiptRepository(BaseRepository[Receipt, ReceiptEntity], IReceiptRepository):

    model = Receipt

    @exception_mapper
    async def create(self, query: CreateReceiptQuery) -> ReceiptEntity:
        model = Receipt(**asdict(query))
        self.session.add(model)
        await self.session.flush()
        await self.session.refresh(model)
        return self.converter.to_domain(model)

    @exception_mapper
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
        stmt = (
            select(Receipt, func.count().over().label("total"))
            .where(
                Receipt.org_id == org_id,
                Receipt.store_id == store_id,
                Receipt.is_active == True,
            )
            .order_by(Receipt.created_at.desc())
        )

        if supplier_id:
            stmt = stmt.where(Receipt.supplier_id == supplier_id)
        if status:
            stmt = stmt.where(Receipt.status == status)
        if date_from:
            stmt = stmt.where(
                Receipt.created_at >= datetime.combine(
                    date_from, datetime.min.time(), tzinfo=timezone.utc,
                )
            )
        if date_to:
            stmt = stmt.where(
                Receipt.created_at < datetime.combine(
                    date_to + timedelta(days=1), datetime.min.time(), tzinfo=timezone.utc,
                )
            )

        stmt = stmt.offset(offset).limit(limit)
        rows = (await self.session.execute(stmt)).all()

        total = rows[0].total if rows else 0

        grouped: OrderedDict[date, list[ReceiptsListItemDTO]] = OrderedDict()
        for row in rows:
            receipt = row.Receipt
            receipt_date = receipt.created_at.date()
            grouped.setdefault(receipt_date, []).append(
                ReceiptsListItemDTO(
                    id=receipt.id,
                    supplier_id=receipt.supplier_id,
                    employee_id=receipt.employee_id,
                    employee_name=receipt.employee_name or "",
                    status=receipt.status or "",
                    total_products=receipt.total_products or 0,
                    total_amount=receipt.total_amount or Decimal(0),
                    receipt_date=receipt.receipt_date,
                    created_at=receipt.created_at,
                )
            )

        groups = [
            ReceiptsListGroupDTO(date=d, receipts=items)
            for d, items in grouped.items()
        ]

        return ReceiptsListResultDTO(groups=groups, total=total)
