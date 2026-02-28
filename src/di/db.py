from typing import AsyncGenerator, TypeVar

from dishka import Provider, provide, Scope
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from di.config import Config

class DBProvider(Provider):
    @provide(scope=Scope.APP, provides=async_sessionmaker)
    async def provide_session_maker(self, config: Config) -> async_sessionmaker:
        
        engine = create_async_engine(config.db.get_pg_url(async_mode=True))
        
        return async_sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)

    @provide(scope=Scope.REQUEST, provides=AsyncSession)
    async def provide_session(
        self,
        sessionmaker: async_sessionmaker,
    ) -> AsyncGenerator[AsyncSession, None]:
        async with sessionmaker() as session:
            yield session

