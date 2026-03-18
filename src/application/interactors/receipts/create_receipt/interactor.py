from datetime import date, timezone, datetime
from decimal import Decimal
from uuid import UUID

from application.base_interactor import Interactor
from application.dto.repository.receipt.query import CreateReceiptQuery
from application.dto.repository.receipt_product.query import CreateReceiptProductQuery
from application.dto.repository.stock_balance.query import CreateStockBalanceQuery
from application.dto.repository.stock_movement.query import CreateStockMovementQuery
from application.exceptions import ObjectNotFoundException
from application.interactors.receipts.create_receipt.dto import CreateReceiptCommand
from application.interface.product_repository import IProductRepository
from application.interface.receipt_product_repository import IReceiptProductRepository
from application.interface.receipt_repository import IReceiptRepository
from application.interface.stock_balance_repository import IStockBalanceRepository
from application.interface.stock_movement_repository import IStockMovementRepository
from application.interface.stock_repository import IStockRepository
from application.interface.uow import IUoW
from domain.entities.receipt import ReceiptEntity
from domain.enums import StockMovementType


class CreateReceiptInteractor(Interactor):

    def __init__(
        self,
        receipt_repository: IReceiptRepository,
        receipt_product_repository: IReceiptProductRepository,
        stock_balance_repository: IStockBalanceRepository,
        stock_movement_repository: IStockMovementRepository,
        stock_repository: IStockRepository,
        product_repository: IProductRepository,
        uow: IUoW,
    ) -> None:
        self._receipt_repo = receipt_repository
        self._receipt_product_repo = receipt_product_repository
        self._stock_balance_repo = stock_balance_repository
        self._stock_movement_repo = stock_movement_repository
        self._stock_repo = stock_repository
        self._product_repo = product_repository
        self._uow = uow

    async def __call__(self, cmd: CreateReceiptCommand) -> ReceiptEntity:
        token = cmd.token_payload
        store_id = cmd.store_id or token.store_id
        stock_id = await self._resolve_stock_id(cmd.stock_id, store_id)

        products = await self._product_repo.get_by_ids(
            [item.product_id for item in cmd.products],
        )
        products_map = {p.id: p for p in products}

        total_amount = Decimal(0)
        total_products = 0
        product_queries: list[CreateReceiptProductQuery] = []
        movement_queries: list[CreateStockMovementQuery] = []

        for item in cmd.products:
            product = products_map.get(item.product_id)
            if not product:
                raise ObjectNotFoundException(
                    fields={"product_id": str(item.product_id)},
                    message="Товар не найден",
                )

            total_price = item.quantity * item.purchase_price
            total_amount += total_price
            total_products += item.quantity

            product_queries.append(
                CreateReceiptProductQuery(
                    receipt_id=None,
                    product_id=item.product_id,
                    product_name=product.name,
                    quantity=item.quantity,
                    purchase_price=item.purchase_price,
                    total_price=total_price,
                )
            )

            movement_queries.append(
                CreateStockMovementQuery(
                    org_id=token.org_id,
                    store_id=store_id,
                    stock_id=stock_id,
                    product_id=item.product_id,
                    type=StockMovementType.RECEIPT.value,
                    quantity=item.quantity,
                    reference_id=None,
                )
            )

            await self._update_stock_balance(
                item.product_id, token.org_id, store_id, stock_id, item.quantity,
            )

        receipt = await self._receipt_repo.create(
            CreateReceiptQuery(
                org_id=token.org_id,
                store_id=store_id,
                stock_id=stock_id,
                supplier_id=cmd.supplier_id,
                receipt_date=cmd.receipt_date or date.today(),
                employee_id=token.sub,
                employee_name=f"{token.first_name} {token.last_name}",
                total_products=total_products,
                total_amount=total_amount,
                invoice_number=cmd.invoice_number,
                notes=cmd.notes,
            )
        )

        for q in product_queries:
            q.receipt_id = receipt.id
        for q in movement_queries:
            q.reference_id = receipt.id

        if product_queries:
            await self._receipt_product_repo.create_many(product_queries)
        if movement_queries:
            await self._stock_movement_repo.create_many(movement_queries)

        await self._uow.commit()
        return receipt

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
        self,
        product_id: UUID,
        org_id: UUID,
        store_id: UUID,
        stock_id: UUID,
        quantity: int,
    ) -> None:
        balance = await self._stock_balance_repo.get_balance(
            product_id=product_id,
            store_id=store_id,
            stock_id=stock_id,
        )
        if balance:
            new_quantity = balance.quantity + quantity
            await self._stock_balance_repo.update_quantity(
                balance_id=balance.id,
                quantity=new_quantity,
            )
        else:
            await self._stock_balance_repo.create(
                CreateStockBalanceQuery(
                    org_id=org_id,
                    store_id=store_id,
                    stock_id=stock_id,
                    product_id=product_id,
                    quantity=quantity,
                )
            )
