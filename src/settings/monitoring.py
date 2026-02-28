from settings.base import Settings


class OTLPSettings(Settings):
    HOST: str
    GRPC_PORT: int = 4317
    IS_ENABLED: bool = True
    HEADER_KEY: str | None = None
    HEADER_VALUE: str | None = None
    SECURE: bool = False

    @property
    def headers(self) -> dict[str, str]:
        if self.HEADER_KEY and self.HEADER_VALUE:
            return {self.HEADER_KEY: self.HEADER_VALUE}
        return {}

    class Config:
        env_prefix = "OTLP_"
