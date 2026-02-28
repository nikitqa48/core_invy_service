from typing import AsyncGenerator

from dishka import Provider, Scope, provide
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from di.config import Config


class MockDBProvider(Provider):
    @provide(scope=Scope.APP, provides=async_sessionmaker)
    async def get_async_session_maker(self, config: Config) -> async_sessionmaker:
        engine = create_async_engine(config.db.get_db_url(async_mode=True, test_mode=True))
        return async_sessionmaker(engine, expire_on_commit=False)

    @provide(scope=Scope.APP, provides=AsyncSession)
    async def get_session(
        self,
        sessionmaker: async_sessionmaker,
    ) -> AsyncGenerator[AsyncSession, None]:
        async with sessionmaker() as session:
            yield session
