import asyncio
from io import BytesIO
from uuid import uuid4

from minio import Minio

from application.interface.file_storage import IFileStorage


class MinIOStorage(IFileStorage):

    def __init__(self, client: Minio, bucket: str, endpoint: str, secure: bool) -> None:
        self._client = client
        self._bucket = bucket
        self._endpoint = endpoint
        self._secure = secure

    async def upload(self, file_data: bytes, filename: str, content_type: str) -> str:
        ext = filename.rsplit(".", 1)[-1] if "." in filename else "png"
        object_name = f"{uuid4()}.{ext}"

        loop = asyncio.get_event_loop()
        await loop.run_in_executor(
            None,
            self._put_object,
            object_name,
            file_data,
            content_type,
        )

        scheme = "https" if self._secure else "http"
        return f"{scheme}://{self._endpoint}/{self._bucket}/{object_name}"

    async def delete(self, file_url: str) -> None:
        object_name = file_url.rsplit("/", 1)[-1]
        loop = asyncio.get_event_loop()
        await loop.run_in_executor(None, self._remove_object, object_name)

    def _put_object(self, object_name: str, data: bytes, content_type: str) -> None:
        self._client.put_object(
            bucket_name=self._bucket,
            object_name=object_name,
            data=BytesIO(data),
            length=len(data),
            content_type=content_type,
        )

    def _remove_object(self, object_name: str) -> None:
        self._client.remove_object(
            bucket_name=self._bucket,
            object_name=object_name,
        )
