from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dicom_updates import DicomUpdates, DicomUpdatesDict


class MetadataUpdates(SdkBaseModel):
    """Exactly one member is set."""

    dicom_updates: Optional[DicomUpdates] = Field(default=UNSET, alias="DICOMUpdates")
    revert_to_version_id: Optional[str] = Field(default=UNSET, alias="revertToVersionId")
    """Specifies the previous image set version ID to revert the current image set back to. You must provide either
    revertToVersionId or DICOMUpdates in your request. A ValidationException error is thrown if both parameters are
    provided at the same time."""


class MetadataUpdatesDict(TypedDict):
    dicom_updates: NotRequired[DicomUpdatesDict]
    revert_to_version_id: NotRequired[str]
