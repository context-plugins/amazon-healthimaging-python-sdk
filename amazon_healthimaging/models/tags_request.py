from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagsRequest(SdkBaseModel):
    tags: dict[str, str]
    """The user-specified key and value tag pairs added to a medical imaging resource."""


class TagsRequestDict(TypedDict):
    tags: dict[str, str]
