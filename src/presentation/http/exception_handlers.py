import http
from typing import NoReturn
from urllib.request import Request

from fastapi.encoders import jsonable_encoder
from pydantic import ValidationError
from starlette.responses import JSONResponse

from application.exceptions import (
    ObjectNotFoundException,
    DuplicateException,
    ReferenceNonExistentObjectException,
    TokenException,
    TokenExpiredException,
    TokenInvalidException,
)
from presentation.http.dto.response import ErrorResponse, FieldBasedExceptionResponseSchema, ValidationErrorResponse


def not_found_exception_handler(_: Request, exc: ObjectNotFoundException) -> JSONResponse:
    schema = FieldBasedExceptionResponseSchema(
        message="Resource not found",
        detail_message=exc.message or "Not found resource by fields",
        fields=exc.fields,
        status_code=http.HTTPStatus.NOT_FOUND,
    )
    return schema.to_response()


def duplicate_exception_handler(_: Request, exc: DuplicateException) -> JSONResponse | NoReturn:
    content = ErrorResponse(message="Object already exists", context={"detail": exc.detail})
    return JSONResponse(content=jsonable_encoder(content), status_code=http.HTTPStatus.CONFLICT)


def reference_non_existent_object_exception_handler(_: Request, exc: ReferenceNonExistentObjectException) -> JSONResponse | NoReturn:
    content = ErrorResponse(message="Attribute references a non-existent object", context={"detail": exc.detail})
    return JSONResponse(content=jsonable_encoder(content), status_code=http.HTTPStatus.CONFLICT)


def token_exception_handler(_: Request, exc: TokenException) -> JSONResponse:
    content = ErrorResponse(message="Ошибка авторизации", context={"detail": exc.detail})
    return JSONResponse(content=jsonable_encoder(content), status_code=http.HTTPStatus.UNAUTHORIZED)


async def pydantic_validation_error_handler(_: Request, exc: ValidationError) -> JSONResponse:
    context = []
    for error in exc.errors():
        msg = str(error["ctx"].get("error")) if error.get("ctx") else error["msg"]
        context.append({"loc": error["loc"], "msg": msg, "type": error["type"]})

    content = ValidationErrorResponse(message="Validation error", context=[context])
    return JSONResponse(
        status_code=http.HTTPStatus.UNPROCESSABLE_ENTITY,
        content=jsonable_encoder(content),
    )
