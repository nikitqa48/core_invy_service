import time

import structlog
from starlette.requests import Request
from starlette.responses import Response
from starlette.types import ASGIApp, Receive, Scope, Send


logger = structlog.stdlib.get_logger("http")


class LoggingMiddleware:
    def __init__(
        self,
        app: ASGIApp,
        logging_request: bool = True,
        logging_response: bool = True,
        logging_headers: bool = True,
    ) -> None:
        self.app = app
        self.logging_request = logging_request
        self.logging_response = logging_response
        self.logging_headers = logging_headers

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return

        request = Request(scope, receive)
        start_time = time.monotonic()

        status_code = 500
        original_send = send

        async def send_wrapper(message):
            nonlocal status_code
            if message["type"] == "http.response.start":
                status_code = message["status"]
            await original_send(message)

        log_data: dict = {
            "method": request.method,
            "path": request.url.path,
        }

        if self.logging_request and self.logging_headers:
            log_data["request_headers"] = dict(request.headers)

        try:
            await self.app(scope, receive, send_wrapper)
        except Exception:
            status_code = 500
            raise
        finally:
            duration_ms = round((time.monotonic() - start_time) * 1000, 2)
            log_data["status_code"] = status_code
            log_data["duration_ms"] = duration_ms

            if status_code >= 500:
                logger.error("HTTP request", **log_data)
            elif status_code >= 400:
                logger.warning("HTTP request", **log_data)
            else:
                logger.info("HTTP request", **log_data)


class TraceParentMiddleware:
    def __init__(self, app: ASGIApp) -> None:
        self.app = app

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return

        request = Request(scope, receive)
        traceparent = request.headers.get("traceparent")
        if traceparent:
            structlog.contextvars.bind_contextvars(traceparent=traceparent)

        try:
            await self.app(scope, receive, send)
        finally:
            structlog.contextvars.unbind_contextvars("traceparent")
