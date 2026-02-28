import http

import httpx
import pytest
from fastapi import FastAPI

from dishka import Provider, Scope, provide

class MockProvider(Provider):
    scope = Scope.REQUEST

    @provide(provides=IAdapter)
    def provide_sbp_adapter_client(self) -> Mock(IAdapter):
        adapter = Mock(IAdapter)
        adapter.some_method = AsyncMock(
            return_value=...
        )
        return adapter


class TestSomeRouter:
    @pytest.mark.parametrize(
        "mock_providers",
        [(MockProvider(),)],
    )
    async def test_something(self, app: FastAPI, client: httpx.AsyncClient):
        url = app.url_path_for("method")
        response = await client.post(
            url, json={...}
        )
        assert response.status_code == http.HTTPStatus.OK

