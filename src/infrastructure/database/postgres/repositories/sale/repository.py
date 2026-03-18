from dataclasses import asdict
from datetime import date, datetime, timedelta, timezone
from decimal import Decimal
from uuid import UUID

from sqlalchemy import case, distinct, func, or_, select

from application.dto.repository.sale.query import CreateSaleQuery
from collections import OrderedDict

from application.interactors.sales.get_sales_list.dto import (
    SalesListGroupDTO,
    SalesListItemDTO,
    SalesListResultDTO,
)
from application.interactors.sales.get_sales_report.dto import (
    SalesReportProductDTO,
    SalesReportResultDTO,
    SalesReportSummaryDTO,
)
from application.interactors.sales.get_today_sales.dto import (
    TodaySaleItemDTO,
    TodaySalesResultDTO,
)
from application.interface.sale_repository import ISaleRepository
from domain.entities.sale import SaleEntity
from infrastructure.database.postgres.exceptions_converter import exception_mapper
from infrastructure.database.postgres.models.product import Product
from infrastructure.database.postgres.models.sale import Sale
from infrastructure.database.postgres.models.sale_product import SaleProduct
from infrastructure.database.postgres.models.stock_balance import StockBalance
from infrastructure.database.postgres.models.stock_movement import StockMovement
from infrastructure.database.postgres.models.store_product import StoreProduct
from infrastructure.database.postgres.repositories.base import BaseRepository


class SaleRepository(BaseRepository[Sale, SaleEntity], ISaleRepository):

    model = Sale

    @exception_mapper
    async def create(self, query: CreateSaleQuery) -> SaleEntity:
        model = Sale(**asdict(query))
        self.session.add(model)
        await self.session.flush()
        await self.session.refresh(model)
        return self.converter.to_domain(model)

    @exception_mapper
    async def get_today_sales(
        self, store_id: UUID, employee_id: UUID | None,
    ) -> TodaySalesResultDTO:
        now = datetime.now(timezone.utc)
        today_start = now.replace(hour=0, minute=0, second=0, microsecond=0)
        yesterday_start = today_start - timedelta(days=1)

        # --- продажи за сегодня ---
        today_stmt = (
            select(Sale)
            .where(
                Sale.store_id == store_id,
                Sale.is_active == True,
                Sale.created_at >= today_start,
            )
        )
        if employee_id:
            today_stmt = today_stmt.where(Sale.employee_id == employee_id)

        today_rows = (await self.session.execute(today_stmt)).scalars().all()

        completed = [r for r in today_rows if r.status == "COMPLETED"]
        revenue = sum((r.total_amount or Decimal(0)) for r in completed)
        sales_count = len(completed)
        average_check = revenue / sales_count if sales_count else Decimal(0)

        returned = [
            r for r in today_rows
            if r.status in ("RETURNED", "PARTIALLY_RETURNED")
        ]
        returns_amount = sum((r.total_amount or Decimal(0)) for r in returned)

        # --- выручка за вчера ---
        yesterday_stmt = (
            select(func.coalesce(func.sum(Sale.total_amount), 0))
            .where(
                Sale.store_id == store_id,
                Sale.is_active == True,
                Sale.status == "COMPLETED",
                Sale.created_at >= yesterday_start,
                Sale.created_at < today_start,
            )
        )
        if employee_id:
            yesterday_stmt = yesterday_stmt.where(Sale.employee_id == employee_id)

        revenue_yesterday = Decimal(str(
            (await self.session.execute(yesterday_stmt)).scalar(),
        ))

        if revenue_yesterday > 0:
            revenue_change_percent = (
                (revenue - revenue_yesterday) / revenue_yesterday * 100
            ).quantize(Decimal("0.1"))
        else:
            revenue_change_percent = Decimal(0)

        # --- последние продажи ---
        sales = [
            TodaySaleItemDTO(
                id=r.id,
                employee_id=r.employee_id,
                employee_name=r.employee_name or "",
                payment_method=r.payment_method or "",
                total_amount=r.total_amount or Decimal(0),
                total_discount=r.total_discount or Decimal(0),
                status=r.status or "",
            )
            for r in sorted(today_rows, key=lambda s: s.created_at, reverse=True)
        ]

        return TodaySalesResultDTO(
            revenue=revenue,
            revenue_yesterday=revenue_yesterday,
            revenue_change_percent=revenue_change_percent,
            sales_count=sales_count,
            average_check=average_check,
            returns_amount=returns_amount,
            sales=sales,
        )

    @exception_mapper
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
        stmt = (
            select(Sale, func.count().over().label("total"))
            .where(
                Sale.org_id == org_id,
                Sale.store_id == store_id,
                Sale.is_active == True,
            )
            .order_by(Sale.created_at.desc())
        )

        if employee_id:
            stmt = stmt.where(Sale.employee_id == employee_id)
        if payment_method:
            stmt = stmt.where(Sale.payment_method == payment_method)
        if status:
            stmt = stmt.where(Sale.status == status)
        if date_from:
            stmt = stmt.where(Sale.created_at >= datetime.combine(date_from, datetime.min.time(), tzinfo=timezone.utc))
        if date_to:
            stmt = stmt.where(Sale.created_at < datetime.combine(date_to + timedelta(days=1), datetime.min.time(), tzinfo=timezone.utc))

        stmt = stmt.offset(offset).limit(limit)
        rows = (await self.session.execute(stmt)).all()

        total = rows[0].total if rows else 0

        grouped: OrderedDict[date, list[SalesListItemDTO]] = OrderedDict()
        for row in rows:
            sale = row.Sale
            sale_date = sale.created_at.date()
            grouped.setdefault(sale_date, []).append(
                SalesListItemDTO(
                    id=sale.id,
                    employee_id=sale.employee_id,
                    employee_name=sale.employee_name or "",
                    status=sale.status or "",
                    payment_method=sale.payment_method or "",
                    total_amount=sale.total_amount or Decimal(0),
                    total_discount=sale.total_discount or Decimal(0),
                    created_at=sale.created_at,
                )
            )

        groups = [
            SalesListGroupDTO(date=d, sales=items)
            for d, items in grouped.items()
        ]

        return SalesListResultDTO(groups=groups, total=total)

    @exception_mapper
    async def get_sales_report(
        self,
        org_id: UUID,
        store_id: UUID,
        date_from: date,
        date_to: date,
    ) -> SalesReportResultDTO:
        date_from_dt = datetime.combine(
            date_from, datetime.min.time(), tzinfo=timezone.utc,
        )
        date_to_dt = datetime.combine(
            date_to + timedelta(days=1), datetime.min.time(), tzinfo=timezone.utc,
        )

        base_filter = [
            Sale.org_id == org_id,
            Sale.store_id == store_id,
            Sale.is_active == True,
            Sale.created_at >= date_from_dt,
            Sale.created_at < date_to_dt,
        ]

        # 1. Выручка и количество чеков
        summary_stmt = (
            select(
                func.coalesce(func.sum(Sale.total_amount), 0).label("revenue"),
                func.count().label("sales_count"),
            )
            .where(*base_filter)
        )
        summary_row = (await self.session.execute(summary_stmt)).one()
        revenue = Decimal(str(summary_row.revenue))
        sales_count = summary_row.sales_count
        avg_check = (revenue / sales_count if sales_count else Decimal(0))

        # 2. Прибыль и покрытие
        profit_stmt = (
            select(
                func.coalesce(func.sum(SaleProduct.profit), 0).label("profit"),
                func.count(distinct(SaleProduct.product_id)).label(
                    "profit_total_products",
                ),
                func.count(distinct(case(
                    (SaleProduct.profit.isnot(None), SaleProduct.product_id),
                ))).label("profit_calculated_for"),
            )
            .join(Sale, SaleProduct.sale_id == Sale.id)
            .where(*base_filter)
        )
        profit_row = (await self.session.execute(profit_stmt)).one()

        # 3. Товары — все товары магазина
        # Подзапрос: продажи за период
        sales_sub = (
            select(
                SaleProduct.product_id,
                func.sum(SaleProduct.total_price).label("revenue"),
                func.sum(SaleProduct.quantity).label("sold_count"),
            )
            .join(Sale, SaleProduct.sale_id == Sale.id)
            .where(*base_filter)
            .group_by(SaleProduct.product_id)
            .subquery()
        )

        # Подзапрос: текущий остаток
        sb_sub = (
            select(
                StockBalance.product_id,
                func.sum(StockBalance.quantity).label("quantity"),
            )
            .where(StockBalance.store_id == store_id)
            .group_by(StockBalance.product_id)
            .subquery()
        )

        # Подзапрос: остаток на начало периода
        # (сумма всех движений до начала периода)
        was_in_stock_sub = (
            select(
                StockMovement.product_id,
                func.sum(case(
                    (StockMovement.type.in_([
                        "RECEIPT", "RETURN", "INVENTORY_SURPLUS", "INITIAL",
                    ]), StockMovement.quantity),
                    else_=-StockMovement.quantity,
                )).label("quantity"),
            )
            .where(
                StockMovement.store_id == store_id,
                StockMovement.created_at < date_from_dt,
            )
            .group_by(StockMovement.product_id)
            .subquery()
        )

        was_in_stock_col = func.coalesce(was_in_stock_sub.c.quantity, 0)

        products_stmt = (
            select(
                StoreProduct.product_id,
                Product.name.label("product_name"),
                func.coalesce(sales_sub.c.revenue, 0).label("revenue"),
                func.coalesce(sales_sub.c.sold_count, 0).label("sold_count"),
                func.coalesce(sb_sub.c.quantity, 0).label("current_stock"),
                was_in_stock_col.label("was_in_stock"),
            )
            .join(Product, Product.id == StoreProduct.product_id)
            .outerjoin(sales_sub, sales_sub.c.product_id == StoreProduct.product_id)
            .outerjoin(sb_sub, sb_sub.c.product_id == StoreProduct.product_id)
            .outerjoin(
                was_in_stock_sub,
                was_in_stock_sub.c.product_id == StoreProduct.product_id,
            )
            .where(
                StoreProduct.store_id == store_id,
                StoreProduct.is_active == True,
                or_(
                    was_in_stock_col > 0,
                    func.coalesce(sales_sub.c.sold_count, 0) > 0,
                ),
            )
            .order_by(func.coalesce(sales_sub.c.revenue, 0).desc())
        )
        product_rows = (await self.session.execute(products_stmt)).all()

        products = [
            SalesReportProductDTO(
                product_id=row.product_id,
                product_name=row.product_name,
                revenue=Decimal(str(row.revenue)),
                sold_count=Decimal(str(row.sold_count)),
                current_stock=int(row.current_stock),
                was_in_stock=max(int(row.was_in_stock), 0),
            )
            for row in product_rows
        ]

        return SalesReportResultDTO(
            summary=SalesReportSummaryDTO(
                revenue=revenue,
                profit=Decimal(str(profit_row.profit)),
                profit_calculated_for=profit_row.profit_calculated_for,
                profit_total_products=profit_row.profit_total_products,
                sales_count=sales_count,
                avg_check=avg_check,
            ),
            products=products,
        )
