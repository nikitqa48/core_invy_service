from abc import ABC, abstractmethod
from typing import Any

from adapters.http_client.dto import HTTPResponse
from adapters.http_client.interface import IHTTPClient


class IHTTPTransport(ABC):
    @abstractmethod
    async def get(
        self,
        url: str,
        headers: dict[str, str] | None = None,
        params: dict[str, Any] | None = None,
    ) -> HTTPResponse:
        ...

    @abstractmethod
    async def post(
        self,
        url: str,
        headers: dict[str, str] | None = None,
        json: dict[str, str] | None = None,
        data: dict[str, Any] | str | None = None,
        file: dict[str, Any] | None = None,
    ) -> Any:
        ...

    @abstractmethod
    async def __aenter__(self) -> "IHTTPTransport":
        """Открывает соединение или сессию, если необходимо."""
        ...

    @abstractmethod
    async def __aexit__(self, exc_type, exc_val, exc_tb) -> None:
        """Закрывает соединение или сессию, если необходимо."""
        ...


class HTTPClient(IHTTPClient):
    def __init__(self, transport: IHTTPTransport) -> None:
        self._transport = transport

    async def __aenter__(self):
        await self._transport.__aenter__()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self._transport.__aexit__(exc_type, exc_val, exc_tb)

    async def get(
        self,
        url: str,
        headers: dict[str, str] | None = None,
        params: dict[str, str] | None = None,
    ) -> HTTPResponse:
        return await self._transport.get(
            url=url,
            headers=headers,
            params=params or {},
        )

    async def post(
        self,
        url: str,
        headers: dict[str, str] | None = None,
        json: dict[str, str] | None = None,
        data: dict[str, Any] | str | None = None,
        file: dict[str, Any] | None = None,
    ) -> HTTPResponse:
        return await self._transport.post(
            url=url,
            headers=headers,
            json=json,
            data=data,
            file=file,
        )
