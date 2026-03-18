import json

from dishka import Provider, provide, Scope

from minio import Minio

from application.interface.file_storage import IFileStorage
from di.config import Config
from infrastructure.storage.minio_storage import MinIOStorage


class StorageProvider(Provider):

    @provide(scope=Scope.APP, provides=Minio)
    def provide_minio_client(self, config: Config) -> Minio:
        settings = config.minio
        client = Minio(
            endpoint=settings.endpoint,
            access_key=settings.MINIO_ACCESS_KEY,
            secret_key=settings.MINIO_SECRET_KEY,
            secure=settings.MINIO_SECURE,
        )
        bucket = settings.MINIO_BUCKET
        if not client.bucket_exists(bucket):
            client.make_bucket(bucket)

        # Публичное чтение
        policy = {
            "Version": "2012-10-17",
            "Statement": [
                {
                    "Sid": "PublicRead",
                    "Effect": "Allow",
                    "Principal": "*",
                    "Action": ["s3:GetObject"],
                    "Resource": [f"arn:aws:s3:::{bucket}/*"],
                }
            ],
        }
        client.set_bucket_policy(bucket, json.dumps(policy))
        return client

    @provide(scope=Scope.APP, provides=IFileStorage)
    def provide_file_storage(self, client: Minio, config: Config) -> IFileStorage:
        settings = config.minio
        return MinIOStorage(
            client=client,
            bucket=settings.MINIO_BUCKET,
            endpoint=settings.endpoint,
            secure=settings.MINIO_SECURE,
        )
