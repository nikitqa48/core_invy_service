from dishka import FromDishka
from dishka.integrations.fastapi import DishkaRoute
from fastapi import APIRouter, Query

from application.common_query import PaginatingFields
from application.interactors.products.get_products_list.dto import GetProductsListCommand
from application.interactors.products.get_products_list.interactor import GetProductListInteractor
from domain.entities.token import TokenPayload
from presentation.http.dto.response import FAIL_RESPONSES

products_router = APIRouter(route_class=DishkaRoute, prefix='products')


@products_router.get(
    "/",
    status_code=200,
    responses=FAIL_RESPONSES,
    response_model=None,
    summary="Получение списка товаров",
)
async def get_products_list(
    interactor: FromDishka[GetProductListInteractor],
    token: FromDishka[TokenPayload],
    limit: int = Query(100, description="Лимит записей"),
    search: str = Query(None, description='Поиск'),
    offset: int = Query(0, description="Смещение"),
) -> None:
    cmd = GetProductsListCommand(
        pagination=PaginatingFields(limit=limit, offset=offset),
        search=search,
        token_payload=token
    )
    return await interactor(cmd=cmd)
