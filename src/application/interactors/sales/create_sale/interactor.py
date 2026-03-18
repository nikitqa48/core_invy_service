from decimal import Decimal
from uuid import UUID

from application.base_interactor import Interactor
from application.dto.repository.sale.query import CreateSaleQuery
from application.dto.repository.sale_product.query import CreateSaleProductQuery
from application.dto.repository.stock_movement.query import CreateStockMovementQuery
from application.exceptions import ObjectNotFoundException
from application.interactors.sales.create_sale.dto import CreateSaleCommand
from application.interface.product_repository import IProductRepository
from application.interface.sale_product_repository import ISaleProductRepository
from application.interface.sale_repository import ISaleRepository
from application.interface.stock_balance_repository import IStockBalanceRepository
from application.interface.stock_movement_repository import IStockMovementRepository
from application.interface.stock_repository import IStockRepository
from application.interface.uow import IUoW
from domain.entities.sale import SaleEntity
from domain.enums import StockMovementType


class CreateSaleInteractor(Interactor):

    def __init__(
        self,
        sale_repository: ISaleRepository,
        sale_product_repository: ISaleProductRepository,
        stock_balance_repository: IStockBalanceRepository,
        stock_movement_repository: IStockMovementRepository,
        stock_repository: IStockRepository,
        product_repository: IProductRepository,
        uow: IUoW,
    ) -> None:
        self._sale_repo = sale_repository
        self._sale_product_repo = sale_product_repository
        self._stock_balance_repo = stock_balance_repository
        self._stock_movement_repo = stock_movement_repository
        self._stock_repo = stock_repository
        self._product_repo = product_repository
        self._uow = uow

    async def __call__(self, cmd: CreateSaleCommand) -> SaleEntity:
        token = cmd.token_payload
        store_id = cmd.store_id or token.store_id
        stock_id = await self._resolve_stock_id(cmd.stock_id, store_id)

        products = await self._product_repo.get_by_ids(
            [item.product_id for item in cmd.products],
        )
        products_map = {p.id: p for p in products}

        total_amount = Decimal(0)
        total_discount = Decimal(0)
        product_queries: list[CreateSaleProductQuery] = []
        movement_queries: list[CreateStockMovementQuery] = []

        for item in cmd.products:
            product = products_map.get(item.product_id)
            if not product:
                raise ObjectNotFoundException(
                    fields={"product_id": str(item.product_id)},
                    message="Товар не найден",
                )

            discount = item.discount_amount or Decimal(0)
            total_price = item.quantity * item.unit_price - discount
            total_amount += total_price
            total_discount += discount

            product_queries.append(
                CreateSaleProductQuery(
                    sale_id=None,
                    product_id=item.product_id,
                    product_name=product.name,
                    sale_type=product.sale_type.value if product.sale_type else None,
                    quantity=item.quantity,
                    unit_price=item.unit_price,
                    discount_amount=discount,
                    total_price=total_price,
                )
            )

            movement_queries.append(
                CreateStockMovementQuery(
                    org_id=token.org_id,
                    store_id=store_id,
                    stock_id=stock_id,
                    product_id=item.product_id,
                    type=StockMovementType.SALE.value,
                    quantity=int(item.quantity),
                    reference_id=None,
                )
            )

            await self._update_stock_balance(item.product_id, store_id, stock_id, item.quantity)

        sale = await self._sale_repo.create(
            CreateSaleQuery(
                org_id=token.org_id,
                store_id=store_id,
                employee_id=token.sub,
                employee_name=f"{token.first_name} {token.last_name}",
                payment_method=cmd.payment_method.value,
                total_amount=total_amount,
                total_discount=total_discount,
                status="COMPLETED",
                notes=cmd.notes,
            )
        )

        for q in product_queries:
            q.sale_id = sale.id
        for q in movement_queries:
            q.reference_id = sale.id

        if product_queries:
            await self._sale_product_repo.create_many(product_queries)
        if movement_queries:
            await self._stock_movement_repo.create_many(movement_queries)

        await self._uow.commit()
        return sale

    async def _resolve_stock_id(self, stock_id: UUID | None, store_id: UUID) -> UUID:
        if stock_id:
            return stock_id
        default_stock = await self._stock_repo.get_default_by_store_id(store_id)
        if not default_stock:
            raise ObjectNotFoundException(
                fields={"store_id": str(store_id)},
                message="Склад по умолчанию не найден",
            )
        return default_stock.id

    async def _update_stock_balance(
        self, product_id: UUID, store_id: UUID, stock_id: UUID, quantity: Decimal,
    ) -> None:
        balance = await self._stock_balance_repo.get_balance(
            product_id=product_id,
            store_id=store_id,
            stock_id=stock_id,
        )
        if balance:
            new_quantity = balance.quantity - int(quantity)
            await self._stock_balance_repo.update_quantity(
                balance_id=balance.id,
                quantity=new_quantity,
            )
