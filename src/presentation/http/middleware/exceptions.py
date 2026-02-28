import http
import logging
from urllib.request import Request

from starlette.responses import JSONResponse
from starlette.types import ASGIApp, Scope, Receive, Send

from presentation.http.dto.response import ErrorResponse


def create_500_response():
    content = ErrorResponse(
        message="Ошибка сервиса", context={"detail": "Внутренняя ошибка сервиса"}
    )
    return JSONResponse(
        status_code=http.HTTPStatus.INTERNAL_SERVER_ERROR, content=content.dict()
    )


class HandleExceptionsMiddleware:
    def __init__(
            self,
            app: ASGIApp,
    ) -> None:
        self.app = app

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        try:
            return await self.app(scope, receive, send)
        except Exception as e:
            logging.exception(e)
            resp = create_500_response()
            await resp(scope, receive, send)


