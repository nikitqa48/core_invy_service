from dishka import Provider, Scope, provide
from sqlalchemy.ext.asyncio import AsyncSession


from application.interface.uow import IUoW

from infrastructure.uow.base import BaseUoW


class UoWProvider(Provider):
    @provide(scope=Scope.REQUEST, provides=IUoW)
    def provide_uow(
        self,
        session: AsyncSession,
        
    ):
        return BaseUoW(
            session=session
        )
