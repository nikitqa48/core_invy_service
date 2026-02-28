from functools import wraps
from typing import Coroutine, Any, TypeVar, Callable

from asyncpg import UniqueViolationError, ForeignKeyViolationError
from application.exceptions import (
    ConverterException,
    DuplicateException,
    RepositoryException,
    ReferenceNonExistentObjectException,
)
from sqlalchemy.exc import SQLAlchemyError, IntegrityError


class PostgresExceptionsConverter:
    def convert_integrity_error_to_app_exception(self, exc: IntegrityError) -> RepositoryException:
        match exc.orig.pgcode:
            case ForeignKeyViolationError.sqlstate:
                return ReferenceNonExistentObjectException(detail=exc.orig.__cause__.detail)
            case UniqueViolationError.sqlstate:
                return DuplicateException(detail=exc.orig.__cause__.detail)
            case _:
                return exc


ReturnType = TypeVar("ReturnType")


def exception_mapper(
    func: Callable[[Any, Any], Coroutine[Any, Any, ReturnType]]
) -> Callable[[Any, Any], Coroutine[Any, Any, ReturnType]]:
    @wraps(func)
    async def wrapped(*args, **kwargs) -> ReturnType:
        try:
            return await func(*args, **kwargs)
        except (RepositoryException, ConverterException):
            raise
        except SQLAlchemyError as err:
            raise RepositoryException(detail=str(err)) from err
        except Exception as e:
            raise ConverterException(
                source=type(args[1]).__name__ if len(args) > 1 else "Unknown",
                target=func.__name__,
                diff={},
                detail=str(e),
            ) from e

    return wrapped
