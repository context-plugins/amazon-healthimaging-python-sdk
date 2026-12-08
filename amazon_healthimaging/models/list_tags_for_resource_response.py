from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ListTagsForResourceResponse(SdkBaseModel):
    tags: dict[str, str]
    """A list of all tags associated with a medical imaging resource."""


class ListTagsForResourceResponseDict(TypedDict):
    tags: dict[str, str]
