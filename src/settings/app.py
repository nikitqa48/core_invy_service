from settings.base import Settings


class AppSettings(Settings):
    ENV: str
    DEBUG: bool
    APP_VERSION: str
    APP_NAME: str
    TRUSTED_HOSTS: list[str] = ["*"]
    HOST: str = "0.0.0.0"
    PORT: int = 8000
