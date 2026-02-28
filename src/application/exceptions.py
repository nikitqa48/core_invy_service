from typing import Any


class AppException(Exception):
    ...


class FieldBasedException(AppException):
    fields: dict[str, Any]
    message: str

    def __init__(self, fields: dict[str, Any], message: str = "", *args):
        self.fields = fields
        self.message = message
        super().__init__(*args)


class ObjectNotFoundException(FieldBasedException):
    ...


class RepositoryException(AppException):
    detail: str

    def __init__(self, detail: str = "", *args):
        self.detail = detail
        super().__init__(*args)


class DuplicateException(RepositoryException):
    ...


class ReferenceNonExistentObjectException(RepositoryException):
    ...


class ConverterException(AppException):
    def __init__(self, source: str, target: str, diff: dict[str, str], detail: str = ""):
        self.source = source
        self.target = target
        self.diff = diff
        self.detail = detail
        message = (
            f"Ошибка конвертации {source} -> {target}. "
            f"Несовпадения: {diff}. {detail}"
        )
        super().__init__(message)


class TokenException(AppException):
    detail: str

    def __init__(self, detail: str = "", *args):
        self.detail = detail
        super().__init__(detail, *args)


class TokenExpiredException(TokenException):
    ...


class TokenInvalidException(TokenException):
    ...


class ExternalCommunicationAPIError:
    ...


class ExternalCommunicationException(AppException):
    ...

