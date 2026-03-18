from application.base_interactor import Interactor
from application.exceptions import ObjectNotFoundException
from application.interactors.inventory.get_inventory_detail.dto import (
    GetInventoryDetailCommand,
    InventoryDetailDTO,
    InventoryDetailProductDTO,
)
from application.interface.inventory_product_repository import IInventoryProductRepository
from application.interface.inventory_repository import IInventoryRepository


class GetInventoryDetailInteractor(Interactor):

    def __init__(
        self,
        inventory_repository: IInventoryRepository,
        inventory_product_repository: IInventoryProductRepository,
    ) -> None:
        self._inventory_repo = inventory_repository
        self._inventory_product_repo = inventory_product_repository

    async def __call__(self, cmd: GetInventoryDetailCommand) -> InventoryDetailDTO:
        inventory = await self._inventory_repo.get_by_id(cmd.inventory_id)
        if not inventory:
            raise ObjectNotFoundException(
                fields={"id": str(cmd.inventory_id)},
                message="Ревизия не найдена",
            )

        products = await self._inventory_product_repo.get_by_inventory_id(
            cmd.inventory_id,
        )

        return InventoryDetailDTO(
            id=inventory.id,
            org_id=inventory.org_id,
            store_id=inventory.store_id,
            stock_id=inventory.stock_id,
            employee_id=inventory.employee_id,
            inventory_date=inventory.inventory_date,
            notes=inventory.notes,
            status=inventory.status.value if inventory.status else None,
            total_checked=inventory.total_checked,
            total_matched=inventory.total_matched,
            total_discrepancy=inventory.total_discrepancy,
            shortage_amount=inventory.shortage_amount,
            surplus_amount=inventory.surplus_amount,
            created_at=inventory.created_at,
            products=[
                InventoryDetailProductDTO(
                    id=p.id,
                    product_id=p.product_id,
                    product_name=p.product_name,
                    expected_quantity=p.expected_quantity,
                    actual_quantity=p.actual_quantity,
                    difference=p.difference,
                )
                for p in products
            ],
        )
