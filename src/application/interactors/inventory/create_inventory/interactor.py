from application.base_interactor import Interactor
from application.dto.repository.inventory.query import CreateInventoryQuery
from application.dto.repository.inventory_product.query import CreateInventoryProductQuery
from application.dto.repository.stock_balance.query import CreateStockBalanceQuery
from application.dto.repository.stock_movement.query import CreateStockMovementQuery
from application.exceptions import ObjectNotFoundException
from application.interactors.inventory.create_inventory.dto import CreateInventoryCommand
from application.interface.inventory_product_repository import IInventoryProductRepository
from application.interface.inventory_repository import IInventoryRepository
from application.interface.stock_balance_repository import IStockBalanceRepository
from application.interface.stock_movement_repository import IStockMovementRepository
from application.interface.stock_repository import IStockRepository
from application.interface.uow import IUoW
from domain.entities.inventory import InventoryEntity
from domain.enums import StockMovementType


class CreateInventoryInteractor(Interactor):

    def __init__(
        self,
        inventory_repository: IInventoryRepository,
        inventory_product_repository: IInventoryProductRepository,
        stock_balance_repository: IStockBalanceRepository,
        stock_movement_repository: IStockMovementRepository,
        stock_repository: IStockRepository,
        uow: IUoW,
    ) -> None:
        self._inventory_repo = inventory_repository
        self._inventory_product_repo = inventory_product_repository
        self._stock_balance_repo = stock_balance_repository
        self._stock_movement_repo = stock_movement_repository
        self._stock_repo = stock_repository
        self._uow = uow

    async def __call__(self, cmd: CreateInventoryCommand) -> InventoryEntity:
        token = cmd.token_payload

        # 1. Определить склад
        stock_id = cmd.stock_id
        if not stock_id:
            default_stock = await self._stock_repo.get_default_by_store_id(token.store_id)
            if not default_stock:
                raise ObjectNotFoundException(
                    fields={"store_id": str(token.store_id)},
                    message="Склад по умолчанию не найден",
                )
            stock_id = default_stock.id

        # 2. Создать инвентаризацию
        inventory = await self._inventory_repo.create(
            CreateInventoryQuery(
                org_id=token.org_id,
                store_id=token.store_id,
                stock_id=stock_id,
                employee_id=token.sub,
                inventory_date=cmd.inventory_date,
                notes=cmd.notes,
                status="COMPLETED",
            )
        )

        # 3. Обработать каждую позицию
        product_queries = []
        movement_queries = []

        for item in cmd.items:
            # Получить текущий баланс
            balance = await self._stock_balance_repo.get_balance(
                product_id=item.product_id,
                store_id=token.store_id,
                stock_id=stock_id,
            )

            expected = balance.quantity if balance else 0
            difference = item.actual_quantity - expected

            # Создать запись inventory_product
            product_queries.append(
                CreateInventoryProductQuery(
                    inventory_id=inventory.id,
                    product_id=item.product_id,
                    product_name=item.product_name,
                    expected_quantity=expected,
                    actual_quantity=item.actual_quantity,
                    difference=difference,
                )
            )

            # Обновить или создать stock_balance
            if balance:
                await self._stock_balance_repo.update_quantity(
                    balance_id=balance.id,
                    quantity=item.actual_quantity,
                )
            else:
                await self._stock_balance_repo.create(
                    CreateStockBalanceQuery(
                        org_id=token.org_id,
                        store_id=token.store_id,
                        stock_id=stock_id,
                        product_id=item.product_id,
                        quantity=item.actual_quantity,
                    )
                )

            # Создать stock_movement если есть разница
            if difference != 0:
                movement_type = (
                    StockMovementType.INVENTORY_SURPLUS
                    if difference > 0
                    else StockMovementType.INVENTORY_SHORTAGE
                )
                movement_queries.append(
                    CreateStockMovementQuery(
                        org_id=token.org_id,
                        store_id=token.store_id,
                        stock_id=stock_id,
                        product_id=item.product_id,
                        type=movement_type.value,
                        quantity=abs(difference),
                        reference_id=inventory.id,
                    )
                )

        # 4. Bulk insert
        if product_queries:
            await self._inventory_product_repo.create_many(product_queries)

        if movement_queries:
            await self._stock_movement_repo.create_many(movement_queries)

        # 5. Коммит
        await self._uow.commit()

        return inventory
