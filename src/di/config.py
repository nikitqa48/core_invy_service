from dishka import Provider, provide, Scope


from settings.app import AppSettings
from settings.auth import AuthSettings

from settings.cors import CorsSettings
from settings.db import DBSettings
from settings.docs import DocsSettings
from settings.logger import LoggingSettings

from settings.requests import HTTPRequestsSettings


from settings.minio import MinIOSettings
from settings.monitoring import OTLPSettings



class Config:
    def __init__(self):
        self.db = DBSettings()
        self.app = AppSettings()
        self.requests = HTTPRequestsSettings()
        self.cors = CorsSettings()
        self.docs = DocsSettings()
        self.logging = LoggingSettings()
        self.monitoring = OTLPSettings()
        self.auth = AuthSettings()
        self.minio = MinIOSettings()


class ConfigProvider(Provider):
    @provide(scope=Scope.APP, provides=Config)
    def provide_config(self) -> Config:
        return Config()
