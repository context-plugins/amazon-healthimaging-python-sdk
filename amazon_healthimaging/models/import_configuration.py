from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dicom_json_metadata_import_configuration import (
    DicomJsonMetadataImportConfiguration,
    DicomJsonMetadataImportConfigurationDict,
)


class ImportConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    dicom_json_metadata_import_configuration: Optional[DicomJsonMetadataImportConfiguration] = Field(
        default=UNSET, alias="dicomJsonMetadataImportConfiguration"
    )


class ImportConfigurationDict(TypedDict):
    dicom_json_metadata_import_configuration: NotRequired[DicomJsonMetadataImportConfigurationDict]
