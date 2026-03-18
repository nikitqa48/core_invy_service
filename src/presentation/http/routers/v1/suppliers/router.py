from dataclasses import asdict

from dishka import FromDishka
from dishka.integrations.fastapi import DishkaRoute
from fastapi import APIRouter

from application.interactors.suppliers.create_supplier.dto import CreateSupplierCommand
from application.interactors.suppliers.create_supplier.interactor import CreateSupplierInteractor
from application.interactors.suppliers.get_suppliers_list.dto import GetSuppliersListCommand
from application.interactors.suppliers.get_suppliers_list.interactor import GetSuppliersListInteractor
from domain.entities.token import TokenPayload
from presentation.http.dto.response import FAIL_RESPONSES
from presentation.http.routers.v1.suppliers.schemas import (
    CreateSupplierRequest,
    SupplierResponse,
)

suppliers_router = APIRouter(route_class=DishkaRoute, prefix='/suppliers')


@suppliers_router.get(
    "/",
    status_code=200,
    responses=FAIL_RESPONSES,
    response_model=list[SupplierResponse],
    summary="Список поставщиков",
)
async def get_suppliers_list(
    interactor: FromDishka[GetSuppliersListInteractor],
    token: FromDishka[TokenPayload],
):
    cmd = GetSuppliersListCommand(token_payload=token)
    result = await interactor(cmd=cmd)
    return [asdict(s) for s in result]


@suppliers_router.post(
    "/",
    status_code=201,
    responses=FAIL_RESPONSES,
    response_model=SupplierResponse,
    summary="Создание поставщика",
)
async def create_supplier(
    body: CreateSupplierRequest,
    interactor: FromDishka[CreateSupplierInteractor],
    token: FromDishka[TokenPayload],
):
    cmd = CreateSupplierCommand(
        token_payload=token,
        name=body.name,
        phone=body.phone,
        email=body.email,
        company=body.company,
        notes=body.notes,
    )
    result = await interactor(cmd=cmd)
    return asdict(result)
