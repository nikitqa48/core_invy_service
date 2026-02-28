from dataclasses import fields
from unittest.mock import Mock


def create_dataclass_mock(class_, **kwargs):
    classfields = {field.name: Mock(field.type) for field in fields(class_)}
    extra = set(kwargs) - set(classfields)
    if extra:
        raise TypeError(f"{class_}() got unexpected keyword arguments {extra!r}")

    return Mock(spec=class_, **kwargs)
