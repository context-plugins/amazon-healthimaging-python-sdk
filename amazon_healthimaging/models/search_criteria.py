from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .search_filter import SearchFilter, SearchFilterDict
from .sort import Sort, SortDict


class SearchCriteria(SdkBaseModel):
    filters: Optional[list[SearchFilter]] = UNSET
    """The filters for the search criteria."""

    sort: Optional[Sort] = UNSET


class SearchCriteriaDict(TypedDict):
    filters: NotRequired[list[SearchFilterDict]]
    sort: NotRequired[SortDict]
