from decimal import Decimal
from uuid import UUID

from application.base_interactor import Interactor
from application.dto.repository.return_product.query import CreateReturnProductQuery
from application.dto.repository.sale_return.query import CreateSaleReturnQuery
from application.dto.repository.stock_movement.query import CreateStockMovementQuery
from application.exceptions import ObjectNotFoundException
from application.interactors.returns.create_return.dto import CreateReturnCommand
from application.interface.product_repository import IProductRepository
from application.interface.return_product_repository import IReturnProductRepository
from application.interface.sale_return_repository import ISaleReturnRepository
from application.interface.stock_balance_repository import IStockBalanceRepository
from application.interface.stock_movement_repository import IStockMovementRepository
from application.interface.stock_repository import IStockRepository
from application.interface.uow import IUoW
from domain.entities.sale_return import SaleReturnEntity
from domain.enums import StockMovementType


class CreateReturnInteractor(Interactor):

    def __init__(
        self,
        sale_return_repository: ISaleReturnRepository,
        return_product_repository: IReturnProductRepository,
        stock_balance_repository: IStockBalanceRepository,
        stock_movement_repository: IStockMovementRepository,
        stock_repository: IStockRepository,
        product_repository: IProductRepository,
        uow: IUoW,
    ) -> None:
        self._return_repo = sale_return_repository
        self._return_product_repo = return_product_repository
        self._stock_balance_repo = stock_balance_repository
        self._stock_movement_repo = stock_movement_repository
        self._stock_repo = stock_repository
        self._product_repo = product_repository
        self._uow = uow

    async def __call__(self, cmd: CreateReturnCommand) -> SaleReturnEntity:
        token = cmd.token_payload
        store_id = cmd.store_id or token.store_id
        stock_id = await self._resolve_stock_id(cmd.stock_id, store_id)

        products = await self._product_repo.get_by_ids(
            [item.product_id for item in cmd.products],
        )
        products_map = {p.id: p for p in products}

        total_amount = Decimal(0)
        product_queries: list[CreateReturnProductQuery] = []
        movement_queries: list[CreateStockMovementQuery] = []

        for item in cmd.products:
            product = products_map.get(item.product_id)
            if not product:
                raise ObjectNotFoundException(
                    fields={"product_id": str(item.product_id)},
                    message="Товар не найден",
                )

            total_price = item.quantity * item.unit_price
            total_amount += total_price

            product_queries.append(
                CreateReturnProductQuery(
                    return_id=None,
                    sale_product_id=item.sale_product_id,
                    product_id=item.product_id,
                    product_name=product.name,
                    quantity=item.quantity,
                    unit_price=item.unit_price,
                    total_price=total_price,
                )
            )

            movement_queries.append(
                CreateStockMovementQuery(
                    org_id=token.org_id,
                    store_id=store_id,
                    stock_id=stock_id,
                    product_id=item.product_id,
                    type=StockMovementType.RETURN.value,
                    quantity=int(item.quantity),
                    reference_id=None,
                )
            )

            await self._update_stock_balance(item.product_id, store_id, stock_id, item.quantity)

        sale_return = await self._return_repo.create(
            CreateSaleReturnQuery(
                org_id=token.org_id,
                store_id=store_id,
                sale_id=cmd.sale_id,
                employee_id=token.sub,
                reason=cmd.reason,
                refund_method=cmd.refund_method.value,
                total_amount=total_amount,
            )
        )

        for q in product_queries:
            q.return_id = sale_return.id
        for q in movement_queries:
            q.reference_id = sale_return.id

        if product_queries:
            await self._return_product_repo.create_many(product_queries)
        if movement_queries:
            await self._stock_movement_repo.create_many(movement_queries)

        await self._uow.commit()
        return sale_return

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
            new_quantity = balance.quantity + int(quantity)
            await self._stock_balance_repo.update_quantity(
                balance_id=balance.id,
                quantity=new_quantity,
            )
