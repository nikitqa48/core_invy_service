from datetime import datetime, timezone
from decimal import Decimal
from uuid import UUID

from sqlalchemy import select, update, or_, func

from dataclasses import asdict

from application.common_query import PaginatingFields
from application.dto.repository.product.query import CreateProductQuery
from application.interface.product_repository import IProductRepository
from domain.entities.product import ProductEntity
from application.interactors.products.get_product_detail.dto import (
    ProductDetailDTO,
    ProductAttributeDTO,
    ProductStockDTO,
    ProductMovementDTO,
)
from application.interactors.products.get_products_list.dto import (
    ProductListItemDTO,
    ProductListCountsDTO,
    ProductListResultDTO,
)
from infrastructure.database.postgres.exceptions_converter import exception_mapper
from infrastructure.database.postgres.models.product import Product
from infrastructure.database.postgres.models.product_attribute import ProductAttribute
from infrastructure.database.postgres.models.sale import Sale
from infrastructure.database.postgres.models.sale_product import SaleProduct
from infrastructure.database.postgres.models.stock import Stock
from infrastructure.database.postgres.models.stock_balance import StockBalance
from infrastructure.database.postgres.models.stock_movement import StockMovement
from infrastructure.database.postgres.models.store_product import StoreProduct
from infrastructure.database.postgres.repositories.base import BaseRepository


class ProductRepository(BaseRepository[Product, ProductEntity], IProductRepository):

    model = Product

    @exception_mapper
    async def create(self, query: CreateProductQuery) -> ProductEntity:
        model = Product(**asdict(query))
        self.session.add(model)
        await self.session.flush()
        await self.session.refresh(model)
        return self.converter.to_domain(model)

    @exception_mapper
    async def clear_image(self, product_id: UUID) -> None:
        stmt = (
            update(Product)
            .where(Product.id == product_id)
            .values(image_url=None)
        )
        await self.session.execute(stmt)

    @exception_mapper
    async def get_by_ids(self, product_ids: list[UUID]) -> list[ProductEntity]:
        stmt = select(Product).where(Product.id.in_(product_ids))
        result = await self.session.execute(stmt)
        return [self.converter.to_domain(m) for m in result.scalars().all()]

    @exception_mapper
    async def get_list_with_details(
        self,
        store_id: UUID,
        pagination: PaginatingFields,
        search: str | None = None,
    ) -> ProductListResultDTO:
        quantity_subq = (
            select(
                StockBalance.product_id,
                func.coalesce(func.sum(StockBalance.quantity), 0).label("total_quantity"),
            )
            .where(StockBalance.store_id == store_id)
            .group_by(StockBalance.product_id)
            .subquery()
        )

        stock_qty = func.coalesce(quantity_subq.c.total_quantity, 0)
        min_stock = func.coalesce(StoreProduct.min_stock, 0)

        statement = (
            select(
                Product,
                stock_qty.label("stock_quantity"),
                StoreProduct.sell_price,
                min_stock.label("min_stock_threshold"),
                func.count().over().label("total"),
            )
            .outerjoin(quantity_subq, Product.id == quantity_subq.c.product_id)
            .outerjoin(
                StoreProduct,
                (Product.id == StoreProduct.product_id) & (StoreProduct.store_id == store_id),
            )
            .where(Product.is_active == True)
        )

        if search:
            search_pattern = f"%{search}%"
            statement = statement.where(
                or_(
                    Product.name.ilike(search_pattern),
                    Product.sku.ilike(search_pattern),
                    Product.barcode.ilike(search_pattern),
                )
            )

        statement = statement.offset(pagination.offset).limit(pagination.limit)
        rows = (await self.session.execute(statement)).all()

        total = rows[0].total if rows else 0
        items = [
            ProductListItemDTO(
                id=row.Product.id,
                name=row.Product.name,
                sku=row.Product.sku,
                barcode=row.Product.barcode,
                sell_price=row.sell_price,
                sale_type=row.Product.sale_type,
                image_url=row.Product.image_url,
                min_stock_threshold=row.min_stock_threshold,
                stock_quantity=row.stock_quantity,
            )
            for row in rows
        ]

        # Counts — один запрос по всему магазину
        counts_stmt = (
            select(
                func.count().label("all_count"),
                func.count().filter(
                    (stock_qty > 0) & (stock_qty <= min_stock)
                ).label("low_count"),
                func.count().filter(
                    stock_qty == 0
                ).label("out_count"),
            )
            .select_from(Product)
            .outerjoin(quantity_subq, Product.id == quantity_subq.c.product_id)
            .outerjoin(
                StoreProduct,
                (Product.id == StoreProduct.product_id) & (StoreProduct.store_id == store_id),
            )
            .where(Product.is_active == True)
        )
        counts_row = (await self.session.execute(counts_stmt)).one()

        return ProductListResultDTO(
            items=items,
            total=total,
            counts=ProductListCountsDTO(
                all=counts_row.all_count,
                low=counts_row.low_count,
                out=counts_row.out_count,
            ),
        )

    @exception_mapper
    async def get_detail(
        self,
        product_id: UUID,
        org_id: UUID,
        store_id: UUID,
    ) -> ProductDetailDTO | None:
        # 1. Товар
        product_stmt = select(Product).where(
            Product.id == product_id,
            Product.org_id == org_id,
            Product.is_active == True,
        )
        product = (await self.session.execute(product_stmt)).scalar_one_or_none()
        if not product:
            return None

        # 2. Цена и мин. порог из store_product
        sp_stmt = select(StoreProduct.sell_price, StoreProduct.min_stock).where(
            StoreProduct.product_id == product_id,
            StoreProduct.store_id == store_id,
        )
        sp_row = (await self.session.execute(sp_stmt)).one_or_none()
        sell_price = sp_row.sell_price if sp_row else None
        min_stock_threshold = sp_row.min_stock if sp_row else 0

        # 3. Атрибуты
        attr_stmt = select(
            ProductAttribute.id, ProductAttribute.key, ProductAttribute.value
        ).where(ProductAttribute.product_id == product_id)
        attr_rows = (await self.session.execute(attr_stmt)).all()
        attributes = [
            ProductAttributeDTO(id=r.id, key=r.key, value=r.value)
            for r in attr_rows
        ]

        # 4. Остатки по складам
        stocks_stmt = (
            select(
                StockBalance.stock_id,
                Stock.name.label("stock_name"),
                StockBalance.quantity,
            )
            .join(Stock, StockBalance.stock_id == Stock.id)
            .where(
                StockBalance.product_id == product_id,
                StockBalance.store_id == store_id,
            )
        )
        stock_rows = (await self.session.execute(stocks_stmt)).all()
        stocks = [
            ProductStockDTO(
                stock_id=r.stock_id, stock_name=r.stock_name, quantity=r.quantity
            )
            for r in stock_rows
        ]

        # 5. total_quantity
        total_quantity = sum(s.quantity for s in stocks)

        # 6. Сумма продаж за текущий месяц
        now = datetime.now(timezone.utc)
        month_start = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        sales_stmt = (
            select(func.coalesce(func.sum(SaleProduct.total_price), 0))
            .join(Sale, SaleProduct.sale_id == Sale.id)
            .where(
                SaleProduct.product_id == product_id,
                Sale.store_id == store_id,
                Sale.created_at >= month_start,
            )
        )
        monthly_sales_amount = (await self.session.execute(sales_stmt)).scalar() or Decimal(0)

        # 7. Последние 10 движений товара
        movements_stmt = (
            select(
                StockMovement.type,
                StockMovement.quantity,
                Stock.name.label("stock_name"),
                StockMovement.reference_id,
                StockMovement.created_at,
            )
            .join(Stock, StockMovement.stock_id == Stock.id)
            .where(
                StockMovement.product_id == product_id,
                StockMovement.store_id == store_id,
            )
            .order_by(StockMovement.created_at.desc())
            .limit(10)
        )
        movement_rows = (await self.session.execute(movements_stmt)).all()
        recent_movements = [
            ProductMovementDTO(
                type=r.type,
                quantity=r.quantity,
                stock_name=r.stock_name,
                reference_id=r.reference_id,
                created_at=r.created_at,
            )
            for r in movement_rows
        ]

        return ProductDetailDTO(
            id=product.id,
            name=product.name,
            sku=product.sku,
            barcode=product.barcode,
            sale_type=product.sale_type,
            image_url=product.image_url,
            is_active=product.is_active,
            sell_price=sell_price,
            min_stock_threshold=min_stock_threshold,
            attributes=attributes,
            stocks=stocks,
            total_quantity=total_quantity,
            monthly_sales_amount=monthly_sales_amount,
            recent_movements=recent_movements,
            created_at=product.created_at,
            updated_at=product.updated_at,
        )
