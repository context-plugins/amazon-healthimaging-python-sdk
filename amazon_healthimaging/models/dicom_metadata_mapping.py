from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DicomMetadataMapping(SdkBaseModel):
    study_instance_uid: str = Field(alias="studyInstanceUID")
    """The Study Instance UID that identifies the study."""

    series_instance_uid: Optional[str] = Field(default=UNSET, alias="seriesInstanceUID")
    """The Series Instance UID that identifies the series. This parameter is optional because the mapping might be at
    the study level."""

    metadata_file_path: str = Field(alias="metadataFilePath")
    """The path to the JSON metadata file relative to inputS3Uri."""


class DicomMetadataMappingDict(TypedDict):
    study_instance_uid: str
    series_instance_uid: NotRequired[str]
    metadata_file_path: str
