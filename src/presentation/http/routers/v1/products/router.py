from dataclasses import asdict
from uuid import UUID

from dishka import FromDishka
from dishka.integrations.fastapi import DishkaRoute
from fastapi import APIRouter, Query

from application.common_query import PaginatingFields
from application.interactors.products.create_product.dto import (
    CreateProductCommand,
    AttributeInput,
)
from application.interactors.products.create_product.interactor import CreateProductInteractor
from application.interactors.products.get_product_detail.dto import GetProductDetailCommand
from application.interactors.products.get_product_detail.interactor import GetProductDetailInteractor
from application.interactors.products.get_products_list.dto import GetProductsListCommand
from application.interactors.products.get_products_list.interactor import GetProductListInteractor
from application.interactors.products.update_product.dto import (
    UpdateProductCommand,
    AttributeInput as UpdateAttributeInput,
)
from application.interactors.products.update_product.interactor import UpdateProductInteractor
from domain.entities.token import TokenPayload
from presentation.http.dto.response import FAIL_RESPONSES
from presentation.http.routers.v1.products.schemas import (
    CreateProductRequest,
    GetProductsListResponse,
    ProductDetailResponse,
    UpdateProductRequest,
)

products_router = APIRouter(route_class=DishkaRoute, prefix='/products')


@products_router.get(
    "/",
    status_code=200,
    responses=FAIL_RESPONSES,
    response_model=GetProductsListResponse,
    summary="Получение списка товаров",
)
async def get_products_list(
    interactor: FromDishka[GetProductListInteractor],
    token: FromDishka[TokenPayload],
    limit: int = Query(100, description="Лимит записей"),
    search: str = Query(None, description='Поиск'),
    offset: int = Query(0, description="Смещение"),
):
    cmd = GetProductsListCommand(
        pagination=PaginatingFields(limit=limit, offset=offset),
        search=search,
        token_payload=token
    )
    result = await interactor(cmd=cmd)
    return asdict(result)


@products_router.post(
    "/",
    status_code=201,
    responses=FAIL_RESPONSES,
    response_model=None,
    summary="Создание товара",
)
async def create_product(
    body: CreateProductRequest,
    interactor: FromDishka[CreateProductInteractor],
    token: FromDishka[TokenPayload],
):
    cmd = CreateProductCommand(
        token_payload=token,
        name=body.name,
        sku=body.sku,
        sell_price=body.sell_price,
        sale_type=body.sale_type,
        barcode=body.barcode,
        image=body.image,
        attributes=[AttributeInput(key=a.key, value=a.value) for a in body.attributes],
        stock_id=body.stock_id,
        quantity=body.quantity,
        min_stock_threshold=body.min_stock_threshold,
    )
    result = await interactor(cmd=cmd)
    return asdict(result)


@products_router.patch(
    "/{product_id}",
    status_code=200,
    responses=FAIL_RESPONSES,
    response_model=None,
    summary="Обновление товара",
)
async def update_product(
    product_id: UUID,
    body: UpdateProductRequest,
    interactor: FromDishka[UpdateProductInteractor],
    token: FromDishka[TokenPayload],
):
    cmd = UpdateProductCommand(
        token_payload=token,
        product_id=product_id,
        name=body.name,
        sku=body.sku,
        barcode=body.barcode,
        sale_type=body.sale_type,
        image=body.image,
        remove_image=body.remove_image,
        sell_price=body.sell_price,
        min_stock_threshold=body.min_stock_threshold,
        attributes=[
            UpdateAttributeInput(key=a.key, value=a.value) for a in body.attributes
        ] if body.attributes is not None else None,
    )
    result = await interactor(cmd=cmd)
    return asdict(result)


@products_router.get(
    "/{product_id}",
    status_code=200,
    responses=FAIL_RESPONSES,
    response_model=ProductDetailResponse,
    summary="Получение детальной информации о товаре",
)
async def get_product_detail(
    product_id: UUID,
    interactor: FromDishka[GetProductDetailInteractor],
    token: FromDishka[TokenPayload],
):
    cmd = GetProductDetailCommand(
        product_id=product_id,
        token_payload=token,
    )
    result = await interactor(cmd=cmd)
    return asdict(result)
