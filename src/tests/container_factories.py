import abc
from typing import Mapping

from dishka import AsyncContainer, make_async_container
from typing_extensions import deprecated

from di.clients import ClientsProvider, HttpClientExternalAuthProvider
from di.config import ConfigProvider
from di.interactor import InteractorProvider
from di.repository import RepositoryProvider
from di.tasks import TasksProvider
from di.templates import TemplateProvider
from di.uow import UoWProvider
from di.user import AuthProvider
from tests.mock_di.auth import MockUserAuthProvider
from tests.mock_di.db import MockDBProvider


class IContainerFactory(abc.ABC):
    @classmethod
    def create(cls, mock_providers: tuple = (), context: Mapping = None) -> AsyncContainer:
        ...


class TestContainerFactory(IContainerFactory):
    @classmethod
    def create(cls, mock_providers: tuple = (), context: Mapping = None) -> AsyncContainer:
        return make_async_container(
            ConfigProvider(),
            UoWProvider(),
            TemplateProvider(),
            InteractorProvider(),
            RepositoryProvider(),
            ClientsProvider(),
            TasksProvider(),
            MockDBProvider(),
            AuthProvider(),
            HttpClientExternalAuthProvider(),
            *mock_providers,
            context=context or {},
        )

