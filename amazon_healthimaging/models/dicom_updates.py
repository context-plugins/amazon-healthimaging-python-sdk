from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DicomUpdates(SdkBaseModel):
    removable_attributes: Optional[str] = Field(default=UNSET, alias="removableAttributes")
    """The DICOM tags to be removed from ImageSetMetadata."""

    updatable_attributes: Optional[str] = Field(default=UNSET, alias="updatableAttributes")
    """The DICOM tags that need to be updated in ImageSetMetadata."""


class DicomUpdatesDict(TypedDict):
    removable_attributes: NotRequired[str]
    updatable_attributes: NotRequired[str]
