import asyncio

from fastapi import APIRouter
from fastapi.responses import JSONResponse
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession
from dishka import FromDishka
from dishka.integrations.fastapi import DishkaRoute

from presentation.http.dto.response import HEALTHCHECK_RESPONSE

healthcheck_router = APIRouter(tags=["Service"], route_class=DishkaRoute)


@healthcheck_router.get("/healthcheck", responses=HEALTHCHECK_RESPONSE)
async def healthcheck(db_session: FromDishka[AsyncSession]) -> JSONResponse:
    """
    Service health check.

    Returning OK status if connected to the database successfully.
    """
    try:
        await db_session.execute(text("SELECT 1"))
    except SQLAlchemyError as exc:
        return JSONResponse(content={"healthcheck": "false", "error": str(exc)}, status_code=500)
    return JSONResponse(content={"healthcheck": "ok"}, status_code=200)
