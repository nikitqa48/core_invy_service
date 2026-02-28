from dataclasses import dataclass, field
from enum import Enum


class Ordering(str, Enum):
    asc = "asc"
    desc = "desc"


@dataclass
class PaginatingFields:
    limit: int = field(default=100)
    offset: int = field(default=0)
    ordering: Ordering = field(default=Ordering.asc)
