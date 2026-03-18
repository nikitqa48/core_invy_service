from uuid import UUID

from settings.base import Settings


class AuthSettings(Settings):
    AUTH_SECRET_KEY: str
