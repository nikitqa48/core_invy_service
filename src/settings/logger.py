from typing import Literal

from settings.base import Settings


class LoggingSettings(Settings):
    LOG_DATE_FMT: str = "%Y-%m-%d %H:%M:%S"
    LOG_LEVEL: str = "INFO"
    LOG_FORMAT: Literal["json", "console", "console_colored"] = "json"
    LOG_REQUEST: bool = True
    LOG_RESPONSE: bool = True
    LOG_HEADERS: bool = True
    IS_DEBUG_LOGGING: bool = True
    AUTO_MASK_LOGS: bool = True

    LOG_SENSITIVE_KEYWORDS = (
        "password",
        "email",
        "token",
        "authorization",
        "first_name",
        "last_name",
        "csrftoken",
        "api_key",
        "ctn",
        "phone",
    )
