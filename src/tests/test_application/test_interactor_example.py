# from unittest.mock import AsyncMock


# @pytest.mark.usefixtures("some_fixture")
class TestUseCase:
    async def test_positive(self, di_container):
        ...
        # interactor = await di_container.get(Interactor)
        # adapter = await di_container.get(IAdapter)
        #
        # adapter.some_method = AsyncMock(
        #     return_value=...
        # )
        #
        # res = await interactor(
        #     Command(
        #         ...
        #     )
        # )
        #
        # adapter.some_method.assert_awaited_once()
        # assert res == ...

