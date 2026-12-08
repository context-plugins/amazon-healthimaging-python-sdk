from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metadata_copies import MetadataCopies, MetadataCopiesDict


class CopySourceImageSetInformation(SdkBaseModel):
    latest_version_id: str = Field(alias="latestVersionId")
    """The latest version identifier for the source image set."""

    dicom_copies: Optional[MetadataCopies] = Field(default=UNSET, alias="DICOMCopies")


class CopySourceImageSetInformationDict(TypedDict):
    latest_version_id: str
    dicom_copies: NotRequired[MetadataCopiesDict]
