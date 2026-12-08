from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .dicom_import_job_properties import DicomImportJobProperties, DicomImportJobPropertiesDict


class GetDicomImportJobResponse(SdkBaseModel):
    job_properties: DicomImportJobProperties = Field(alias="jobProperties")


class GetDicomImportJobResponseDict(TypedDict):
    job_properties: DicomImportJobPropertiesDict
