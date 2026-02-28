import http
from typing import Any

from pydantic import BaseModel, Field
from starlette.responses import JSONResponse


class ErrorResponse(BaseModel):
    message: str = Field(example="Произошла ошибка при обработке запроса")
    context: dict[str, Any] | list[list[dict[str, Any]]] | None = Field(
        example={"detail": "Подробное описание ошибки"}
    )


class ValidationErrorResponse(ErrorResponse):
    context: list[list[dict[str, Any]]] = Field(
        example=[
            [
                {
                    "loc": ["loc(body/query/nested/)", "field"],
                    "msg": "field required",
                    "type": "type_error.missing",
                }
            ]
        ]
    )


class Response400(ErrorResponse):
    message: str = "Ошибка в запросе"
    ...


class Response401(ErrorResponse):
    message: str = "Ошибка авторизации"
    ...


class Response402(ErrorResponse):
    message: str = "Недостаточно средств"


class Response403(ErrorResponse):
    message: str = "Доступ запрещен"
    ...


class Response404(ErrorResponse):
    message: str = "Объект не найден"


class Response409(ErrorResponse):
    message: str = "Объект с такими данными уже существует"


class Response422(ValidationErrorResponse):
    message: str = "Ошибка валидации"


class Response500(ErrorResponse):
    message: str = "Внутренняя ошибка сервера"


class Response501(Response500):
    ...


class Response502(Response500):
    ...


class Response520(Response500):
    ...


RESPONSE_200 = {200: {"content": {"application/json": {"example": {"detail": "ok"}}}}}

RESPONSE_400 = {400: {"model": Response400}}
RESPONSE_401 = {401: {"model": Response401}}
RESPONSE_402 = {402: {"model": Response402}}
RESPONSE_403 = {403: {"model": Response403}}
RESPONSE_404 = {404: {"model": Response404}}
RESPONSE_409 = {409: {"model": Response409}}
RESPONSE_422 = {422: {"model": Response422}}
RESPONSE_500 = {500: {"model": Response500}}
RESPONSE_501 = {501: {"model": Response501}}
RESPONSE_502 = {502: {"model": Response502}}
RESPONSE_520 = {520: {"model": Response520}}
FAIL_RESPONSES = (
    RESPONSE_400
    | RESPONSE_401
    | RESPONSE_403
    | RESPONSE_404
    | RESPONSE_409
    | RESPONSE_422
    | RESPONSE_500
    | RESPONSE_501
    | RESPONSE_502
    | RESPONSE_520
)

OK_CONTENT = {"detail": "ok"}
OK_CONTENT_DOC_SCHEMA = {"content": {"application/json": {"example": OK_CONTENT}}}

HEALTHCHECK_RESPONSE = {
    200: {"content": {"application/json": {"example": {"healthcheck": "ok"}}}},
    500: {
        "content": {"application/json": {"example": {"healthcheck": "false", "error": "string"}}}
    },
}


class FieldBasedExceptionResponseSchema(BaseModel):
    status_code: http.HTTPStatus = http.HTTPStatus.BAD_REQUEST
    fields: dict[str, Any]
    message: str | None = "Error handling request"
    detail_message: str | None = "Invalid fields"

    @property
    def context(self) -> dict[str, Any]:
        fields = [f"{field}={val}" for field, val in self.fields.items()]
        return {"detail": f"{self.detail_message}: {', '.join(fields)}"}

    def to_response(self):
        content = ErrorResponse(message=self.message, context=self.context)
        return JSONResponse(content=content.dict(), status_code=self.status_code)
