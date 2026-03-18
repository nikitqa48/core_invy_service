from dataclasses import asdict
from datetime import date
from uuid import UUID

from dishka import FromDishka
from dishka.integrations.fastapi import DishkaRoute
from fastapi import APIRouter, Query

from application.interactors.returns.create_return.dto import (
    CreateReturnCommand,
    ReturnProductInput,
)
from application.interactors.returns.create_return.interactor import CreateReturnInteractor
from application.interactors.returns.get_return_detail.dto import GetReturnDetailCommand
from application.interactors.returns.get_return_detail.interactor import GetReturnDetailInteractor
from application.interactors.returns.get_returns_list.dto import GetReturnsListCommand
from application.interactors.returns.get_returns_list.interactor import GetReturnsListInteractor
from domain.entities.token import TokenPayload
from presentation.http.dto.response import FAIL_RESPONSES
from presentation.http.routers.v1.returns.schemas import (
    CreateReturnRequest,
    CreateReturnResponse,
    ReturnDetailResponse,
    ReturnsListResponse,
)

returns_router = APIRouter(route_class=DishkaRoute, prefix='/returns')


@returns_router.get(
    "/",
    status_code=200,
    responses=FAIL_RESPONSES,
    response_model=ReturnsListResponse,
    summary="Список возвратов",
)
async def get_returns_list(
    interactor: FromDishka[GetReturnsListInteractor],
    token: FromDishka[TokenPayload],
    store_id: UUID | None = Query(None, description="Фильтр по магазину"),
    employee_id: UUID | None = Query(None, description="Фильтр по сотруднику"),
    date_from: date | None = Query(None, description="Дата начала (YYYY-MM-DD)"),
    date_to: date | None = Query(None, description="Дата конца (YYYY-MM-DD)"),
    limit: int = Query(20, ge=1, le=100, description="Кол-во записей"),
    offset: int = Query(0, ge=0, description="Смещение"),
):
    cmd = GetReturnsListCommand(
        token_payload=token,
        store_id=store_id,
        employee_id=employee_id,
        date_from=date_from,
        date_to=date_to,
        limit=limit,
        offset=offset,
    )
    result = await interactor(cmd=cmd)
    return asdict(result)


@returns_router.get(
    "/{return_id}",
    status_code=200,
    responses=FAIL_RESPONSES,
    response_model=ReturnDetailResponse,
    summary="Детали возврата",
)
async def get_return_detail(
    return_id: UUID,
    interactor: FromDishka[GetReturnDetailInteractor],
    token: FromDishka[TokenPayload],
):
    cmd = GetReturnDetailCommand(return_id=return_id, token_payload=token)
    result = await interactor(cmd=cmd)
    return asdict(result)


@returns_router.post(
    "/",
    status_code=201,
    responses=FAIL_RESPONSES,
    response_model=CreateReturnResponse,
    summary="Оформление возврата",
)
async def create_return(
    body: CreateReturnRequest,
    interactor: FromDishka[CreateReturnInteractor],
    token: FromDishka[TokenPayload],
):
    cmd = CreateReturnCommand(
        token_payload=token,
        sale_id=body.sale_id,
        refund_method=body.refund_method,
        store_id=body.store_id,
        stock_id=body.stock_id,
        reason=body.reason,
        products=[
            ReturnProductInput(
                sale_product_id=p.sale_product_id,
                product_id=p.product_id,
                quantity=p.quantity,
                unit_price=p.unit_price,
            )
            for p in body.products
        ],
    )
    result = await interactor(cmd=cmd)
    return asdict(result)
