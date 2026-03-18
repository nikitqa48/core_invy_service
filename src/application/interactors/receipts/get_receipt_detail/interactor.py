from application.base_interactor import Interactor
from application.exceptions import ObjectNotFoundException
from application.interactors.receipts.get_receipt_detail.dto import (
    GetReceiptDetailCommand,
    ReceiptDetailDTO,
    ReceiptDetailProductDTO,
)
from application.interface.receipt_product_repository import IReceiptProductRepository
from application.interface.receipt_repository import IReceiptRepository


class GetReceiptDetailInteractor(Interactor):

    def __init__(
        self,
        receipt_repository: IReceiptRepository,
        receipt_product_repository: IReceiptProductRepository,
    ) -> None:
        self._receipt_repo = receipt_repository
        self._receipt_product_repo = receipt_product_repository

    async def __call__(self, cmd: GetReceiptDetailCommand) -> ReceiptDetailDTO:
        receipt = await self._receipt_repo.get_by_id(cmd.receipt_id)
        if not receipt:
            raise ObjectNotFoundException(
                fields={"id": str(cmd.receipt_id)},
                message="Приёмка не найдена",
            )

        receipt_products = await self._receipt_product_repo.get_by_receipt_id(
            cmd.receipt_id,
        )

        return ReceiptDetailDTO(
            id=receipt.id,
            org_id=receipt.org_id,
            store_id=receipt.store_id,
            stock_id=receipt.stock_id,
            supplier_id=receipt.supplier_id,
            employee_id=receipt.employee_id,
            employee_name=receipt.employee_name,
            receipt_date=receipt.receipt_date,
            invoice_number=receipt.invoice_number,
            notes=receipt.notes,
            status=receipt.status.value if receipt.status else None,
            total_products=receipt.total_products,
            total_amount=receipt.total_amount,
            created_at=receipt.created_at,
            products=[
                ReceiptDetailProductDTO(
                    id=p.id,
                    product_id=p.product_id,
                    product_name=p.product_name,
                    quantity=p.quantity,
                    purchase_price=p.purchase_price,
                    total_price=p.total_price,
                )
                for p in receipt_products
            ],
        )
