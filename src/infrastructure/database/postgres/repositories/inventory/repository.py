from collections import OrderedDict
from dataclasses import asdict
from datetime import date, datetime, timedelta, timezone
from decimal import Decimal
from uuid import UUID

from sqlalchemy import func, select

from application.dto.repository.inventory.query import CreateInventoryQuery
from application.interactors.inventory.get_inventories_list.dto import (
    InventoriesListGroupDTO,
    InventoriesListItemDTO,
    InventoriesListResultDTO,
)
from application.interface.inventory_repository import IInventoryRepository
from domain.entities.inventory import InventoryEntity
from infrastructure.database.postgres.exceptions_converter import exception_mapper
from infrastructure.database.postgres.models.inventory import Inventory
from infrastructure.database.postgres.repositories.base import BaseRepository


class InventoryRepository(BaseRepository[Inventory, InventoryEntity], IInventoryRepository):

    model = Inventory

    @exception_mapper
    async def create(self, query: CreateInventoryQuery) -> InventoryEntity:
        model = Inventory(**asdict(query))
        self.session.add(model)
        await self.session.flush()
        await self.session.refresh(model)
        return self.converter.to_domain(model)

    @exception_mapper
    async def get_list_filtered(
        self,
        org_id: UUID,
        store_id: UUID,
        status: str | None = None,
        date_from: date | None = None,
        date_to: date | None = None,
        limit: int = 20,
        offset: int = 0,
    ) -> InventoriesListResultDTO:
        stmt = (
            select(Inventory, func.count().over().label("total"))
            .where(
                Inventory.org_id == org_id,
                Inventory.store_id == store_id,
                Inventory.is_active == True,
            )
            .order_by(Inventory.created_at.desc())
        )

        if status:
            stmt = stmt.where(Inventory.status == status)
        if date_from:
            stmt = stmt.where(
                Inventory.created_at >= datetime.combine(
                    date_from, datetime.min.time(), tzinfo=timezone.utc,
                )
            )
        if date_to:
            stmt = stmt.where(
                Inventory.created_at < datetime.combine(
                    date_to + timedelta(days=1), datetime.min.time(), tzinfo=timezone.utc,
                )
            )

        stmt = stmt.offset(offset).limit(limit)
        rows = (await self.session.execute(stmt)).all()

        total = rows[0].total if rows else 0

        grouped: OrderedDict[date, list[InventoriesListItemDTO]] = OrderedDict()
        for row in rows:
            inv = row.Inventory
            inv_date = inv.created_at.date()
            grouped.setdefault(inv_date, []).append(
                InventoriesListItemDTO(
                    id=inv.id,
                    stock_id=inv.stock_id,
                    employee_id=inv.employee_id,
                    inventory_date=inv.inventory_date,
                    status=inv.status or "",
                    total_checked=inv.total_checked or 0,
                    total_matched=inv.total_matched or 0,
                    total_discrepancy=inv.total_discrepancy or 0,
                    shortage_amount=inv.shortage_amount or Decimal(0),
                    surplus_amount=inv.surplus_amount or Decimal(0),
                    created_at=inv.created_at,
                )
            )

        groups = [
            InventoriesListGroupDTO(date=d, inventories=items)
            for d, items in grouped.items()
        ]

        return InventoriesListResultDTO(groups=groups, total=total)
