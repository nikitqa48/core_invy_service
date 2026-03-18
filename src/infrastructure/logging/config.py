import logging
import sys
from typing import Literal

import structlog


def _sanitize_sensitive_keys(
    sensitive_keys: tuple[str, ...],
    replacement: str,
) -> structlog.types.Processor:
    def processor(
        logger: structlog.types.WrappedLogger,
        method_name: str,
        event_dict: structlog.types.EventDict,
    ) -> structlog.types.EventDict:
        for key in list(event_dict.keys()):
            if key.lower() in sensitive_keys:
                event_dict[key] = replacement
        return event_dict

    return processor


def configure_logging(
    level: str = "INFO",
    log_format: Literal["json", "console", "console_colored"] = "json",
    sensitive_keys: tuple[str, ...] = (),
    sensitive_replacement: str = "***",
    service_name: str = "stock_service",
    service_version: str = "0.0.0",
) -> None:
    shared_processors: list[structlog.types.Processor] = [
        structlog.contextvars.merge_contextvars,
        structlog.stdlib.add_logger_name,
        structlog.stdlib.add_log_level,
        structlog.stdlib.ExtraAdder(),
        structlog.processors.TimeStamper(fmt="iso"),
        structlog.processors.StackInfoRenderer(),
        structlog.processors.UnicodeDecoder(),
    ]

    if sensitive_keys:
        shared_processors.append(
            _sanitize_sensitive_keys(sensitive_keys, sensitive_replacement)
        )

    if log_format == "json":
        renderer = structlog.processors.JSONRenderer()
    elif log_format == "console_colored":
        renderer = structlog.dev.ConsoleRenderer(colors=True)
    else:
        renderer = structlog.dev.ConsoleRenderer(colors=False)

    structlog.configure(
        processors=[
            *shared_processors,
            structlog.stdlib.ProcessorFormatter.wrap_for_formatter,
        ],
        logger_factory=structlog.stdlib.LoggerFactory(),
        wrapper_class=structlog.stdlib.BoundLogger,
        cache_logger_on_first_use=True,
    )

    formatter = structlog.stdlib.ProcessorFormatter(
        processors=[
            structlog.stdlib.ProcessorFormatter.remove_processors_meta,
            renderer,
        ],
        foreign_pre_chain=shared_processors,
    )

    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(formatter)

    root_logger = logging.getLogger()
    root_logger.handlers.clear()
    root_logger.addHandler(handler)
    root_logger.setLevel(getattr(logging, level.upper(), logging.INFO))

    for noisy_logger in ("uvicorn", "uvicorn.access", "uvicorn.error"):
        logging.getLogger(noisy_logger).handlers.clear()
        logging.getLogger(noisy_logger).propagate = True
