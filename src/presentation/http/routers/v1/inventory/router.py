from dataclasses import asdict
from datetime import date
from uuid import UUID

from dishka import FromDishka
from dishka.integrations.fastapi import DishkaRoute
from fastapi import APIRouter, Query

from application.interactors.inventory.create_inventory.dto import (
    CreateInventoryCommand,
    InventoryItemInput,
)
from application.interactors.inventory.create_inventory.interactor import CreateInventoryInteractor
from application.interactors.inventory.get_inventories_list.dto import GetInventoriesListCommand
from application.interactors.inventory.get_inventories_list.interactor import GetInventoriesListInteractor
from application.interactors.inventory.get_inventory_detail.dto import GetInventoryDetailCommand
from application.interactors.inventory.get_inventory_detail.interactor import GetInventoryDetailInteractor
from domain.entities.token import TokenPayload
from presentation.http.dto.response import FAIL_RESPONSES
from presentation.http.routers.v1.inventory.schemas import (
    CreateInventoryRequest,
    InventoriesListResponse,
    InventoryDetailResponse,
)

inventory_router = APIRouter(route_class=DishkaRoute, prefix='/inventory')


@inventory_router.get(
    "/",
    status_code=200,
    responses=FAIL_RESPONSES,
    response_model=InventoriesListResponse,
    summary="Список ревизий",
)
async def get_inventories_list(
    interactor: FromDishka[GetInventoriesListInteractor],
    token: FromDishka[TokenPayload],
    store_id: UUID | None = Query(None, description="Фильтр по магазину"),
    status: str | None = Query(None, description="COMPLETED"),
    date_from: date | None = Query(None, description="Дата начала (YYYY-MM-DD)"),
    date_to: date | None = Query(None, description="Дата конца (YYYY-MM-DD)"),
    limit: int = Query(20, ge=1, le=100, description="Кол-во записей"),
    offset: int = Query(0, ge=0, description="Смещение"),
):
    cmd = GetInventoriesListCommand(
        token_payload=token,
        store_id=store_id,
        status=status,
        date_from=date_from,
        date_to=date_to,
        limit=limit,
        offset=offset,
    )
    result = await interactor(cmd=cmd)
    return asdict(result)


@inventory_router.get(
    "/{inventory_id}",
    status_code=200,
    responses=FAIL_RESPONSES,
    response_model=InventoryDetailResponse,
    summary="Детали ревизии",
)
async def get_inventory_detail(
    inventory_id: UUID,
    interactor: FromDishka[GetInventoryDetailInteractor],
    token: FromDishka[TokenPayload],
):
    cmd = GetInventoryDetailCommand(
        inventory_id=inventory_id,
        token_payload=token,
    )
    result = await interactor(cmd=cmd)
    return asdict(result)


@inventory_router.post(
    "/",
    status_code=201,
    responses=FAIL_RESPONSES,
    response_model=None,
    summary="Создание инвентаризации",
)
async def create_inventory(
    body: CreateInventoryRequest,
    interactor: FromDishka[CreateInventoryInteractor],
    token: FromDishka[TokenPayload],
):
    cmd = CreateInventoryCommand(
        token_payload=token,
        inventory_date=body.inventory_date,
        stock_id=body.stock_id,
        notes=body.notes,
        items=[
            InventoryItemInput(
                product_id=item.product_id,
                product_name=item.product_name,
                actual_quantity=item.actual_quantity,
            )
            for item in body.items
        ],
    )
    result = await interactor(cmd=cmd)
    return asdict(result)
