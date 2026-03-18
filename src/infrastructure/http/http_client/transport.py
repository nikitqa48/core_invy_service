import json
import logging
from typing import Any

import aiohttp
from aiohttp import FormData

from infrastructure.http.http_client.dto import HTTPResponse
from infrastructure.http.http_client.encoder import CustomJsonEncoder
from infrastructure.http.http_client.exception_handling import http_client_exception_mapper
from infrastructure.http.http_client.http_client import IHTTPTransport
from infrastructure.logging.http_logger import HTTPClientLogger


class AioHttpTransport(IHTTPTransport):
    def __init__(
        self,
        session: aiohttp.ClientSession | None = None,
    ) -> None:
        self._session = session
        self._own_session = session is None

    async def __aenter__(self) -> "AioHttpTransport":
        if self._own_session and self._session is None:
            self._session = aiohttp.ClientSession(
                trace_configs=[
                    HTTPClientLogger(
                        request_loglevel=logging.INFO,
                        content_loglevel=logging.INFO,
                    )
                ],
                json_serialize=lambda obj: json.dumps(
                    obj,
                    indent=4,
                    sort_keys=True,
                    cls=CustomJsonEncoder,
                ),
            )
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb) -> None:
        """Закрываем сессию, если она была создана."""
        await self.close()

    @http_client_exception_mapper
    async def get(
        self,
        url: str,
        headers: dict[str, str] | None = None,
        params: dict[str, Any] | None = None,
    ) -> HTTPResponse:
        if self._session is None:
            raise Exception("Session is not initialized.")  # noqa: TRY002

        async with self._session.get(
            url,
            headers=headers,
            params=params or {},
        ) as response:
            status_code = response.status
            content_type = response.headers.get("Content-Type")
            if not content_type:
                data = await response.text()
            elif "application/json" in content_type:
                data = await response.json()
            elif "application/xml" in content_type or "text/xml" in content_type:
                data = await response.text()
            elif "application/octet-stream" in content_type:
                data = await response.read()
            else:
                data = await response.text()

            return HTTPResponse(status_code=status_code, data=data)

    @http_client_exception_mapper
    async def post(
        self,
        url: str,
        headers: dict[str, str] | None = None,
        json: dict[str, str] | None = None,
        data: dict[str, Any] | str | None = None,
        file: dict[str, Any] | None = None,
    ) -> HTTPResponse:
        if self._session is None:
            raise Exception("Session is not initialized.")  # noqa: TRY002

        if file:
            data = FormData()
            data.add_field(**file)

        async with self._session.post(
            url,
            headers=headers,
            data=data,
            json=json,
        ) as response:
            content_type = response.headers.get("Content-Type")

            if not content_type:
                result = await response.text()
            elif "application/json" in content_type:
                result = await response.json()
            elif "application/xml" in content_type or "text/xml" in content_type:
                result = await response.text()
            else:
                result = await response.text()

            return HTTPResponse(status_code=response.status, data=result)

    async def close(self) -> None:
        """Закрываем сессию, если она была создана."""
        if self._own_session and self._session:
            await self._session.close()
            self._session = None
