from uuid import UUID

from settings.base import Settings


class AuthSettings(Settings):
    AUTH_SECRET_KEY: str
    AUTH_CLIENT_ID: UUID
    AUTH_SERVICE_URL: str
    AUTH_REDIRECT_URL: str
    AUTH_SERVICE_LOGIN: str
    AUTH_SERVICE_PASSWORD: str
