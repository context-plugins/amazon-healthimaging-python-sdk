from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CopyDestinationImageSet(SdkBaseModel):
    image_set_id: str = Field(alias="imageSetId")
    """The image set identifier for the destination image set."""

    latest_version_id: str = Field(alias="latestVersionId")
    """The latest version identifier for the destination image set."""


class CopyDestinationImageSetDict(TypedDict):
    image_set_id: str
    latest_version_id: str
