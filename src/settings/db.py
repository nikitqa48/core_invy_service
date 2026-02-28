from pydantic import PostgresDsn


from settings.base import Settings


class DBSettings(Settings):
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_HOST: str
    POSTGRES_DB_NAME: str
    POSTGRES_PORT: int = 5432

    def get_pg_url(self, async_mode: bool = True):
        return PostgresDsn.build(
            scheme="postgresql+asyncpg" if async_mode else "postgresql",
            user=self.POSTGRES_USER,
            password=self.POSTGRES_PASSWORD,
            host=self.POSTGRES_HOST,
            path=f"/{self.POSTGRES_DB_NAME}",
            port=self.POSTGRES_PORT,
        )
    