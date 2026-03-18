from settings.base import Settings


class MinIOSettings(Settings):
    MINIO_HOST: str
    MINIO_PORT: int = 9000
    MINIO_ACCESS_KEY: str
    MINIO_SECRET_KEY: str
    MINIO_BUCKET: str = "products"
    MINIO_SECURE: bool = False

    @property
    def endpoint(self) -> str:
        return f"{self.MINIO_HOST}:{self.MINIO_PORT}"
