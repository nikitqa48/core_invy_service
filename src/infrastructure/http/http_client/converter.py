from typing import Callable

from adaptix import Retort, loader
from adaptix.conversion import allow_unlinked_optional
from domain.types import Money


def get_dict_to_model_converter(class_: type) -> Callable:
    retort = Retort(recipe=[allow_unlinked_optional(), loader(Money, lambda x: Money(x))])

    def convert_resp_item_to_model_dto(item: dict) -> dict:
        return retort.load(item, class_)

    return convert_resp_item_to_model_dto
