import logging

import aiohttp


class HTTPClientLogger(aiohttp.TraceConfig):
    def __init__(
        self,
        request_loglevel: int = logging.INFO,
        content_loglevel: int = logging.INFO,
    ) -> None:
        super().__init__()
        self._request_loglevel = request_loglevel
        self._content_loglevel = content_loglevel
        self._logger = logging.getLogger("http.client")

        self.on_request_start.append(self._on_request_start)
        self.on_request_end.append(self._on_request_end)
        self.on_request_exception.append(self._on_request_exception)

    async def _on_request_start(
        self,
        session: aiohttp.ClientSession,
        trace_config_ctx: aiohttp.tracing.SimpleNamespace,
        params: aiohttp.TraceRequestStartParams,
    ) -> None:
        self._logger.log(
            self._request_loglevel,
            "HTTP request started",
            extra={
                "method": params.method,
                "url": str(params.url),
            },
        )

    async def _on_request_end(
        self,
        session: aiohttp.ClientSession,
        trace_config_ctx: aiohttp.tracing.SimpleNamespace,
        params: aiohttp.TraceRequestEndParams,
    ) -> None:
        self._logger.log(
            self._content_loglevel,
            "HTTP request completed",
            extra={
                "method": params.method,
                "url": str(params.url),
                "status": params.response.status,
            },
        )

    async def _on_request_exception(
        self,
        session: aiohttp.ClientSession,
        trace_config_ctx: aiohttp.tracing.SimpleNamespace,
        params: aiohttp.TraceRequestExceptionParams,
    ) -> None:
        self._logger.error(
            "HTTP request failed",
            extra={
                "method": params.method,
                "url": str(params.url),
                "exception": str(params.exception),
            },
        )
