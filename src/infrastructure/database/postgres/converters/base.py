from abc import ABC, abstractmethod
from typing import Generic, TypeVar

M = TypeVar("M")
D = TypeVar("D")


class BaseConverter(ABC, Generic[M, D]):

    @abstractmethod
    def to_domain(self, model: M) -> D:
        ...

    @abstractmethod
    def to_model(self, domain: D) -> M:
        ...
