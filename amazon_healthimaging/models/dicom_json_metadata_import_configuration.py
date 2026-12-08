from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .dicom_metadata_mapping import DicomMetadataMapping, DicomMetadataMappingDict


class DicomJsonMetadataImportConfiguration(SdkBaseModel):
    dicom_metadata_mappings: list[DicomMetadataMapping] = Field(alias="dicomMetadataMappings")
    """Maps DCM files to their metadata."""


class DicomJsonMetadataImportConfigurationDict(TypedDict):
    dicom_metadata_mappings: list[DicomMetadataMappingDict]
