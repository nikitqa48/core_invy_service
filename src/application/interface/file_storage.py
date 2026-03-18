from abc import ABC, abstractmethod


class IFileStorage(ABC):

    @abstractmethod
    async def upload(self, file_data: bytes, filename: str, content_type: str) -> str:
        """Загружает файл и возвращает URL."""
        ...

    @abstractmethod
    async def delete(self, file_url: str) -> None:
        """Удаляет файл по URL."""
        ...
