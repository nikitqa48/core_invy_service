from abc import ABC, abstractmethod
from typing import Generic, TypeVar

P = TypeVar("P")
C = TypeVar("C")
R = TypeVar("R")


class BasePresentationConverter(ABC, Generic[P, C, R]):

    @abstractmethod
    def to_command(self, dto: P) -> C:
        ...

    @abstractmethod
    def to_response(self, result: R) -> dict:
        ...
