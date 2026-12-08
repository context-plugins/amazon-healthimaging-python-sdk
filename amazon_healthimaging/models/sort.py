from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.sort_field import SortFieldOrStr
from .enums.sort_order import SortOrderOrStr


class Sort(SdkBaseModel):
    sort_order: SortOrderOrStr = Field(alias="sortOrder")
    """The sort order for search criteria."""

    sort_field: SortFieldOrStr = Field(alias="sortField")
    """The sort field for search criteria."""


class SortDict(TypedDict):
    sort_order: SortOrderOrStr
    sort_field: SortFieldOrStr
