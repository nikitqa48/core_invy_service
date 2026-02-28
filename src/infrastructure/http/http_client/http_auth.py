import abc
import functools
import http
from typing import Annotated, Awaitable, Callable

from adapters.http_client.dto import HTTPResponse
from adapters.http_client.interface import IHTTPClient

RequestFunctionType = Callable[[...], Awaitable[HTTPResponse]]


class AuthStrategy(abc.ABC):
    @abc.abstractmethod
    def decorate_request_call(
        self,
        func: RequestFunctionType,
    ) -> RequestFunctionType:
        ...


class JWTAuthStrategy(AuthStrategy):
    access_token: str = None
    refresh_token: str = None
    login_url: str = None
    refresh_url: str = None
    _login: str = None
    _password: str = None
    http_client: IHTTPClient = None

    def __init__(
        self,
        login_url: str,
        refresh_url: str,
        login: str,
        password: str,
        http_client: IHTTPClient,
    ):
        self.login_url = login_url
        self.refresh_url = refresh_url
        self.http_client = http_client
        self._login = login
        self._password = password

    def decorate_request_call(
        self,
        func: RequestFunctionType,
    ) -> RequestFunctionType:
        @functools.wraps(func)
        async def wrapper(*args, **kwargs) -> HTTPResponse:
            headers = kwargs.get("headers") or {}
            if self.access_token is None:
                # если это первый вызов, то авторизуемся и получаем пару токенов
                await self.login()

            kwargs["headers"] = self.saturate_headers(headers)
            response = await func(*args, **kwargs)

            if response.status_code == http.HTTPStatus.UNAUTHORIZED:
                # если access_token токен истек, пробуем обновить пару токенов
                await self.refresh()

                kwargs["headers"] = self.saturate_headers(headers)
                response = await func(*args, **kwargs)

            return response

        return wrapper

    @abc.abstractmethod
    async def login(self) -> Annotated[str, "access_token"]:
        ...

    @abc.abstractmethod
    async def refresh(self) -> Annotated[str, "access_token"]:
        ...

    def saturate_headers(self, headers: dict[str, str] | None) -> dict[str, str] | None:
        headers["Authorization"] = f"Bearer {self.access_token}"
        return headers


class BasicAuthStrategy(AuthStrategy):
    def decorate_request_call(
        self,
        func: RequestFunctionType,
    ) -> RequestFunctionType:
        raise NotImplementedError
