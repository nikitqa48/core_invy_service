import logging
from contextlib import asynccontextmanager

from fastapi import APIRouter
from dishka import make_async_container, AsyncContainer
from dishka.integrations.fastapi import setup_dishka
from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from starlette.middleware.cors import CORSMiddleware
from starlette.middleware.trustedhost import TrustedHostMiddleware
import uvicorn

from pydantic import ValidationError
from opentelemetry.instrumentation.aiohttp_client import AioHttpClientInstrumentor
from opentelemetry.instrumentation.logging import LoggingInstrumentor
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
from opentelemetry.instrumentation.sqlalchemy import SQLAlchemyInstrumentor
from observability.logger.config import LoggingConfig, SensitivityConfig, ApplicationConfig
from observability.logger.configure import configure_logging
from observability.logger.integrations.fastapi_framework.middleware import LoggingMiddleware
from observability.trace.integrations.fastapi import TraceParentMiddleware
from observability.trace.trace import TracerFactory

from presentation.http.exception_handlers import not_found_exception_handler, pydantic_validation_error_handler, duplicate_exception_handler, reference_non_existent_object_exception_handler, token_exception_handler
from presentation.http.middleware.exceptions import HandleExceptionsMiddleware
from di.auth import AuthProvider
from di.config import Config, ConfigProvider
from di.db import DBProvider
from di.repository import RepositoryProvider
from di.uow import UoWProvider
from application.exceptions import ObjectNotFoundException, DuplicateException, ReferenceNonExistentObjectException, TokenException
from presentation.http.routers.healthcheck import healthcheck_router
from presentation.http.routers.v1.router import api_router as api_v1_router

config = Config()

app_config = ApplicationConfig(
    name="stock_service",
    version=config.app.APP_VERSION,
)
configure_logging(
    cfg=LoggingConfig(
        format=config.logging.LOG_FORMAT,
        level=config.logging.LOG_LEVEL,
        application=app_config,
        sensitivity=SensitivityConfig(
            keys=config.logging.LOG_SENSITIVE_KEYWORDS,
            replacement="***",
        ),
    ),
)

if config.monitoring.IS_ENABLED:
    tracer_factory = TracerFactory(
        service_name=app_config.name,
        service_version=app_config.version,
        deployment_environment=config.app.ENV,
    )

    provider = tracer_factory.configure_grpc(
        endpoint=f"http://{config.monitoring.HOST}:{config.monitoring.GRPC_PORT}",
        headers=config.monitoring.headers,
        insecure=not config.monitoring.SECURE,
    )

    tracer = provider.get_tracer(app_config.name, app_config.version)


@asynccontextmanager
async def lifespan(application: FastAPI):
    yield
    if config.monitoring.IS_ENABLED:
        provider.shutdown()


logger = logging.getLogger(__name__)


def include_routers(app) -> None:
    api_v1 = APIRouter(prefix="/api/v1")
    api_v1.include_router(api_v1_router)
    app.include_router(api_v1)
    app.include_router(healthcheck_router)


def create_di_container() -> AsyncContainer:
    return make_async_container(
        ConfigProvider(),
        DBProvider(),
        AuthProvider(),
        UoWProvider(),
        RepositoryProvider(),
    )


def setup_exceptions_handling(app) -> None:
    # auth exceptions
    app.add_exception_handler(TokenException, token_exception_handler)

    # logic exceptions
    app.add_exception_handler(DuplicateException, duplicate_exception_handler)
    app.add_exception_handler(ReferenceNonExistentObjectException, reference_non_existent_object_exception_handler)
    app.add_exception_handler(ObjectNotFoundException, not_found_exception_handler)

    # pydantic exceptions
    app.add_exception_handler(RequestValidationError, pydantic_validation_error_handler)
    app.add_exception_handler(ValidationError, pydantic_validation_error_handler)

    app.add_middleware(HandleExceptionsMiddleware)


def setup_logging(config, app):
    app.middleware("http")(LoggingMiddleware(
        logging_request=config.logging.LOG_REQUEST,
        logging_response=config.logging.LOG_RESPONSE,
        logging_headers=config.logging.LOG_HEADERS,
    ))
    app.middleware("http")(TraceParentMiddleware())
    LoggingInstrumentor().instrument(set_logging_format=True)
    AioHttpClientInstrumentor().instrument()
    FastAPIInstrumentor().instrument_app(app)
    SQLAlchemyInstrumentor().instrument()


def create_fastapi_app() -> FastAPI:
    app = FastAPI(
        debug=config.app.DEBUG,
        title="stock_service",
        openapi_url=config.docs.OPENAPI_URL,
        lifespan=lifespan,
    )

    setup_logging(config, app)
    setup_exceptions_handling(app)
    include_routers(app)

    app.add_middleware(
        CORSMiddleware, allow_origins=config.cors.CORS_ALLOW_ORIGINS,
        allow_credentials=config.cors.CORS_ALLOW_CREDENTIALS,
        allow_methods=config.cors.CORS_ALLOW_METHODS,
        allow_headers=config.cors.CORS_ALLOW_HEADERS
    )
    app.add_middleware(
        TrustedHostMiddleware, allowed_hosts=config.app.TRUSTED_HOSTS
    )

    return app


def create_app() -> FastAPI:
    app = create_fastapi_app()
    container = create_di_container()
    setup_dishka(container, app)
    return app


app = create_app()


if __name__ == "__main__":
    uvicorn.run(app, host=config.app.HOST, port=config.app.PORT)
