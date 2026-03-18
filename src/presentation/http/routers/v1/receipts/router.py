from dataclasses import asdict
from datetime import date
from uuid import UUID

from dishka import FromDishka
from dishka.integrations.fastapi import DishkaRoute
from fastapi import APIRouter, Query

from application.interactors.receipts.create_receipt.dto import (
    CreateReceiptCommand,
    ReceiptProductInput,
)
from application.interactors.receipts.create_receipt.interactor import CreateReceiptInteractor
from application.interactors.receipts.get_receipt_detail.dto import GetReceiptDetailCommand
from application.interactors.receipts.get_receipt_detail.interactor import GetReceiptDetailInteractor
from application.interactors.receipts.get_receipts_list.dto import GetReceiptsListCommand
from application.interactors.receipts.get_receipts_list.interactor import GetReceiptsListInteractor
from domain.entities.token import TokenPayload
from presentation.http.dto.response import FAIL_RESPONSES
from presentation.http.routers.v1.receipts.schemas import (
    CreateReceiptRequest,
    CreateReceiptResponse,
    ReceiptDetailResponse,
    ReceiptsListResponse,
)

receipts_router = APIRouter(route_class=DishkaRoute, prefix='/receipts')


@receipts_router.get(
    "/",
    status_code=200,
    responses=FAIL_RESPONSES,
    response_model=ReceiptsListResponse,
    summary="Список приёмок",
)
async def get_receipts_list(
    interactor: FromDishka[GetReceiptsListInteractor],
    token: FromDishka[TokenPayload],
    store_id: UUID | None = Query(None, description="Фильтр по магазину"),
    supplier_id: UUID | None = Query(None, description="Фильтр по поставщику"),
    status: str | None = Query(None, description="COMPLETED | CANCELLED"),
    date_from: date | None = Query(None, description="Дата начала (YYYY-MM-DD)"),
    date_to: date | None = Query(None, description="Дата конца (YYYY-MM-DD)"),
    limit: int = Query(20, ge=1, le=100, description="Кол-во записей"),
    offset: int = Query(0, ge=0, description="Смещение"),
):
    cmd = GetReceiptsListCommand(
        token_payload=token,
        store_id=store_id,
        supplier_id=supplier_id,
        status=status,
        date_from=date_from,
        date_to=date_to,
        limit=limit,
        offset=offset,
    )
    result = await interactor(cmd=cmd)
    return asdict(result)


@receipts_router.get(
    "/{receipt_id}",
    status_code=200,
    responses=FAIL_RESPONSES,
    response_model=ReceiptDetailResponse,
    summary="Детали приёмки",
)
async def get_receipt_detail(
    receipt_id: UUID,
    interactor: FromDishka[GetReceiptDetailInteractor],
    token: FromDishka[TokenPayload],
):
    cmd = GetReceiptDetailCommand(receipt_id=receipt_id, token_payload=token)
    result = await interactor(cmd=cmd)
    return asdict(result)


@receipts_router.post(
    "/",
    status_code=201,
    responses=FAIL_RESPONSES,
    response_model=CreateReceiptResponse,
    summary="Оформление приёмки товара",
)
async def create_receipt(
    body: CreateReceiptRequest,
    interactor: FromDishka[CreateReceiptInteractor],
    token: FromDishka[TokenPayload],
):
    cmd = CreateReceiptCommand(
        token_payload=token,
        supplier_id=body.supplier_id,
        store_id=body.store_id,
        stock_id=body.stock_id,
        receipt_date=body.receipt_date,
        invoice_number=body.invoice_number,
        notes=body.notes,
        products=[
            ReceiptProductInput(
                product_id=p.product_id,
                quantity=p.quantity,
                purchase_price=p.purchase_price,
            )
            for p in body.products
        ],
    )
    result = await interactor(cmd=cmd)
    return asdict(result)
