from dishka import Provider, Scope, provide
from opentelemetry import trace
from opentelemetry.trace import Tracer

from di.config import Config


class MonitoringProvider(Provider):
    @provide(scope=Scope.APP, provides=Tracer)
    def provide_tracer(self, config: Config) -> Tracer:
        return trace.get_tracer(config.app.APP_NAME)
