from dataclasses import dataclass
from typing import Any


@dataclass
class HTTPResponse:
    status_code: int
    data: Any
