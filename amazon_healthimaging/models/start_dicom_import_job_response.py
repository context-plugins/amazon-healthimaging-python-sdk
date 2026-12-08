from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.job_status_aws_health_imaging_start_dicom_import_job_api import (
    JobStatusAwsHealthImagingStartDicomImportJobApiOrStr,
)


class StartDicomImportJobResponse(SdkBaseModel):
    datastore_id: str = Field(alias="datastoreId")
    """The data store identifier."""

    job_id: str = Field(alias="jobId")
    """The import job identifier."""

    job_status: JobStatusAwsHealthImagingStartDicomImportJobApiOrStr = Field(alias="jobStatus")
    """The import job status."""

    submitted_at: RFC3339DateTime = Field(alias="submittedAt")
    """The timestamp when the import job was submitted."""


class StartDicomImportJobResponseDict(TypedDict):
    datastore_id: str
    job_id: str
    job_status: JobStatusAwsHealthImagingStartDicomImportJobApiOrStr
    submitted_at: RFC3339DateTime
