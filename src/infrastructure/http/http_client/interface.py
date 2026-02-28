from abc import ABC, abstractmethod
from typing import Any

from adapters.http_client.dto import HTTPResponse


class IHTTPClient(ABC):
    @abstractmethod
    async def get(
        self,
        url: str,
        headers: dict[str, str] | None = None,
        params: dict[str, Any] | None = None,
        **kwargs: Any,
    ) -> HTTPResponse:
        ...

    @abstractmethod
    async def post(
        self,
        url: str,
        headers: dict[str, str] | None = None,
        json: dict[str, Any] | None = None,
        data: dict[str, Any] | str | None = None,
        file: dict[str, Any] | None = None,
        **kwargs: Any,
    ) -> HTTPResponse:
        ...
