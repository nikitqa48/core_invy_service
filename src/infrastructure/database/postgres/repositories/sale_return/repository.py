from dataclasses import asdict
from datetime import date, datetime, timedelta, timezone
from decimal import Decimal
from uuid import UUID

from sqlalchemy import func, select

from application.dto.repository.sale_return.query import CreateSaleReturnQuery
from collections import OrderedDict

from application.interactors.returns.get_returns_list.dto import (
    ReturnsListGroupDTO,
    ReturnsListItemDTO,
    ReturnsListResultDTO,
)
from application.interface.sale_return_repository import ISaleReturnRepository
from domain.entities.sale_return import SaleReturnEntity
from infrastructure.database.postgres.exceptions_converter import exception_mapper
from infrastructure.database.postgres.models.sale_return import SaleReturn
from infrastructure.database.postgres.repositories.base import BaseRepository


class SaleReturnRepository(BaseRepository[SaleReturn, SaleReturnEntity], ISaleReturnRepository):

    model = SaleReturn

    @exception_mapper
    async def create(self, query: CreateSaleReturnQuery) -> SaleReturnEntity:
        model = SaleReturn(**asdict(query))
        self.session.add(model)
        await self.session.flush()
        await self.session.refresh(model)
        return self.converter.to_domain(model)

    @exception_mapper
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
        stmt = (
            select(SaleReturn, func.count().over().label("total"))
            .where(
                SaleReturn.org_id == org_id,
                SaleReturn.store_id == store_id,
            )
            .order_by(SaleReturn.created_at.desc())
        )

        if employee_id:
            stmt = stmt.where(SaleReturn.employee_id == employee_id)
        if date_from:
            stmt = stmt.where(SaleReturn.created_at >= datetime.combine(date_from, datetime.min.time(), tzinfo=timezone.utc))
        if date_to:
            stmt = stmt.where(SaleReturn.created_at < datetime.combine(date_to + timedelta(days=1), datetime.min.time(), tzinfo=timezone.utc))

        stmt = stmt.offset(offset).limit(limit)
        rows = (await self.session.execute(stmt)).all()

        total = rows[0].total if rows else 0

        grouped: OrderedDict[date, list[ReturnsListItemDTO]] = OrderedDict()
        for row in rows:
            sale_return = row.SaleReturn
            return_date = sale_return.created_at.date()
            grouped.setdefault(return_date, []).append(
                ReturnsListItemDTO(
                    id=sale_return.id,
                    sale_id=sale_return.sale_id,
                    employee_id=sale_return.employee_id,
                    refund_method=sale_return.refund_method or "",
                    total_amount=sale_return.total_amount or Decimal(0),
                    created_at=sale_return.created_at,
                )
            )

        groups = [
            ReturnsListGroupDTO(date=d, returns=items)
            for d, items in grouped.items()
        ]

        return ReturnsListResultDTO(groups=groups, total=total)
