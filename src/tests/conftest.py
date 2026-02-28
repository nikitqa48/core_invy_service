import httpx
import pytest
import pytest_asyncio
from dishka import AsyncContainer, Provider
from dishka.integrations.fastapi import setup_dishka
from fastapi import FastAPI
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine


from di.config import Config, ConfigProvider
from infrastructure.database.repositories.declarative import Base
from main import create_fastapi_app
from tests.container_factories import IContainerFactory, TestContainerFactory


@pytest.fixture(scope="function")
def container_maker_factory() -> IContainerFactory:
    return TestContainerFactory()


@pytest.fixture(scope="function")
def mock_providers() -> tuple[Provider]:
    return tuple()


@pytest.fixture(scope="function")
def container_maker(
    container_maker_factory: IContainerFactory, mock_providers: tuple[Provider]
) -> AsyncContainer:
    return container_maker_factory.create(mock_providers=mock_providers)


@pytest.fixture(scope="function")
async def di_container(container_maker: AsyncContainer) -> AsyncContainer:
    async with container_maker() as container:
        yield container


@pytest_asyncio.fixture(scope="function")
async def config(di_container) -> Config:
    return await di_container.get(Config)


@pytest_asyncio.fixture(scope="function")
async def app(container_maker) -> FastAPI:
    app = create_fastapi_app()
    setup_dishka(container_maker, app)
    return app


@pytest_asyncio.fixture(scope="function")
async def client(app: FastAPI) -> httpx.AsyncClient:
    async with httpx.AsyncClient(
        app=app, base_url="http://localhost:8000"
    ) as ac:
        yield ac


@pytest.fixture(scope="class", autouse=True)
async def prepare_db() -> None:
    config = ConfigProvider().provide_config()
    engine_test = create_async_engine(config.db.get_db_url(async_mode=True, test_mode=True))
    metadata = Base.metadata
    metadata.bind = engine_test

    async with engine_test.begin() as conn:
        await conn.run_sync(metadata.drop_all)
        await conn.run_sync(metadata.create_all)
    yield
    async with engine_test.begin() as conn:
        await conn.run_sync(metadata.drop_all)


@pytest.fixture(scope="function")
async def db_session(di_container: AsyncContainer) -> AsyncSession:
    async with di_container() as container:
        yield await container.get(AsyncSession)


@pytest.fixture(scope="function", autouse=True)
async def truncate_db(db_session: AsyncSession) -> None:
    yield

    metadata = Base.metadata
    table_names = ",".join((table.name for table in reversed(metadata.sorted_tables)))
    await db_session.execute(text(f"TRUNCATE TABLE {table_names} RESTART IDENTITY CASCADE;"))
    await db_session.commit()


