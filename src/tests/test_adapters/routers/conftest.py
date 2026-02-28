import pytest

from tests.container_factories import IContainerFactory, TestContainerFactory


@pytest.fixture(scope="function")
def container_maker_factory() -> IContainerFactory:
    return TestContainerFactory()
