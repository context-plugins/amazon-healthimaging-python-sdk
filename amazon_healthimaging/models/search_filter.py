from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.operator import OperatorOrStr
from .search_by_attribute_value import SearchByAttributeValue, SearchByAttributeValueDict


class SearchFilter(SdkBaseModel):
    values: list[SearchByAttributeValue]
    """The search filter values."""

    operator: OperatorOrStr
    """The search filter operator for imageSetDateTime."""


class SearchFilterDict(TypedDict):
    values: list[SearchByAttributeValueDict]
    operator: OperatorOrStr
