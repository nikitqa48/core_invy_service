from abc import ABC, abstractmethod
from typing import Generic, TypeVar
from uuid import UUID

from application.common_query import PaginatingFields

T = TypeVar("T")


class IBaseRepository(ABC, Generic[T]):

    @abstractmethod
    async def get_by_id(self, obj_id: UUID) -> T | None:
        ...

    @abstractmethod
    async def get_list(self, pagination: PaginatingFields, search: str | None = None) -> list[T]:
        ...

    @abstractmethod
    async def create(self, obj: T) -> T:
        ...

    @abstractmethod
    async def update(self, obj_id: UUID, query) -> T:
        ...

    @abstractmethod
    async def get_by_org_id(self, org_id: UUID) -> list[T]:
        ...

    @abstractmethod
    async def delete(self, obj_id: UUID) -> None:
        ...
