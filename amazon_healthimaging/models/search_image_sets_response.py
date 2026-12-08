from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_sets_metadata_summary import ImageSetsMetadataSummary, ImageSetsMetadataSummaryDict
from .sort import Sort, SortDict


class SearchImageSetsResponse(SdkBaseModel):
    image_sets_metadata_summaries: list[ImageSetsMetadataSummary] = Field(alias="imageSetsMetadataSummaries")
    """The model containing the image set results."""

    sort: Optional[Sort] = UNSET
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for pagination results."""


class SearchImageSetsResponseDict(TypedDict):
    image_sets_metadata_summaries: list[ImageSetsMetadataSummaryDict]
    sort: NotRequired[SortDict]
    next_token: NotRequired[str]
