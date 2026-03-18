from dataclasses import asdict
from datetime import date
from decimal import Decimal
from uuid import UUID

from dishka import FromDishka
from dishka.integrations.fastapi import DishkaRoute
from fastapi import APIRouter, Query

from application.interactors.sales.create_sale.dto import (
    CreateSaleCommand,
    SaleProductInput,
)
from application.interactors.sales.create_sale.interactor import CreateSaleInteractor
from application.interactors.sales.get_sale_detail.dto import GetSaleDetailCommand
from application.interactors.sales.get_sale_detail.interactor import GetSaleDetailInteractor
from application.interactors.sales.get_sales_list.dto import GetSalesListCommand
from application.interactors.sales.get_sales_list.interactor import GetSalesListInteractor
from application.interactors.sales.get_sales_report.dto import GetSalesReportCommand
from application.interactors.sales.get_sales_report.interactor import GetSalesReportInteractor
from application.interactors.sales.get_today_sales.dto import GetTodaySalesCommand
from application.interactors.sales.get_today_sales.interactor import GetTodaySalesInteractor
from domain.entities.token import TokenPayload
from presentation.http.dto.response import FAIL_RESPONSES
from presentation.http.routers.v1.sales.schemas import (
    CreateSaleRequest,
    CreateSaleResponse,
    SaleDetailResponse,
    SalesListResponse,
    SalesReportResponse,
    TodaySalesResponse,
)

sales_router = APIRouter(route_class=DishkaRoute, prefix='/sales')


@sales_router.get(
    "/today",
    status_code=200,
    responses=FAIL_RESPONSES,
    response_model=TodaySalesResponse,
    summary="Продажи за сегодня",
)
async def get_today_sales(
    interactor: FromDishka[GetTodaySalesInteractor],
    token: FromDishka[TokenPayload],
):
    cmd = GetTodaySalesCommand(token_payload=token)
    result = await interactor(cmd=cmd)
    return asdict(result)


@sales_router.get(
    "/reports",
    status_code=200,
    responses=FAIL_RESPONSES,
    response_model=SalesReportResponse,
    summary="Отчёт по продажам",
)
async def get_sales_report(
    interactor: FromDishka[GetSalesReportInteractor],
    token: FromDishka[TokenPayload],
    date_from: date = Query(..., description="Дата начала (YYYY-MM-DD)"),
    date_to: date = Query(..., description="Дата конца (YYYY-MM-DD)"),
):
    cmd = GetSalesReportCommand(
        token_payload=token,
        date_from=date_from,
        date_to=date_to,
    )
    result = await interactor(cmd=cmd)
    return asdict(result)


@sales_router.get(
    "/{sale_id}",
    status_code=200,
    responses=FAIL_RESPONSES,
    response_model=SaleDetailResponse,
    summary="Детали продажи",
)
async def get_sale_detail(
    sale_id: UUID,
    interactor: FromDishka[GetSaleDetailInteractor],
    token: FromDishka[TokenPayload],
):
    cmd = GetSaleDetailCommand(sale_id=sale_id, token_payload=token)
    result = await interactor(cmd=cmd)
    return asdict(result)


@sales_router.get(
    "/",
    status_code=200,
    responses=FAIL_RESPONSES,
    response_model=SalesListResponse,
    summary="Список продаж",
)
async def get_sales_list(
    interactor: FromDishka[GetSalesListInteractor],
    token: FromDishka[TokenPayload],
    store_id: UUID | None = Query(None, description="Фильтр по магазину"),
    employee_id: UUID | None = Query(None, description="Фильтр по сотруднику"),
    payment_method: str | None = Query(None, description="CASH | BANK | QR | MIXED"),
    status: str | None = Query(None, description="COMPLETED | RETURNED | PARTIALLY_RETURNED"),
    date_from: date | None = Query(None, description="Дата начала (YYYY-MM-DD)"),
    date_to: date | None = Query(None, description="Дата конца (YYYY-MM-DD)"),
    limit: int = Query(20, ge=1, le=100, description="Кол-во записей"),
    offset: int = Query(0, ge=0, description="Смещение"),
):
    cmd = GetSalesListCommand(
        token_payload=token,
        store_id=store_id,
        employee_id=employee_id,
        payment_method=payment_method,
        status=status,
        date_from=date_from,
        date_to=date_to,
        limit=limit,
        offset=offset,
    )
    result = await interactor(cmd=cmd)
    return asdict(result)


@sales_router.post(
    "/",
    status_code=201,
    responses=FAIL_RESPONSES,
    response_model=CreateSaleResponse,
    summary="Оформление продажи",
)
async def create_sale(
    body: CreateSaleRequest,
    interactor: FromDishka[CreateSaleInteractor],
    token: FromDishka[TokenPayload],
):
    cmd = CreateSaleCommand(
        token_payload=token,
        store_id=body.store_id,
        stock_id=body.stock_id,
        payment_method=body.payment_method,
        notes=body.notes,
        products=[
            SaleProductInput(
                product_id=p.product_id,
                quantity=p.quantity,
                unit_price=p.unit_price,
                discount_amount=p.discount_amount,
            )
            for p in body.products
        ],
    )
    result = await interactor(cmd=cmd)
    return asdict(result)
