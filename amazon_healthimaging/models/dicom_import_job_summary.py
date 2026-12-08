from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.job_status import JobStatusOrStr


class DicomImportJobSummary(SdkBaseModel):
    job_id: str = Field(alias="jobId")
    """The import job identifier."""

    job_name: str = Field(alias="jobName")
    """The import job name."""

    job_status: JobStatusOrStr = Field(alias="jobStatus")
    """The filters for listing import jobs based on status."""

    datastore_id: str = Field(alias="datastoreId")
    """The data store identifier."""

    data_access_role_arn: Optional[str] = Field(default=UNSET, alias="dataAccessRoleArn")
    """The Amazon Resource Name (ARN) that grants permissions to access medical imaging resources."""

    ended_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endedAt")
    """The timestamp when an import job ended."""

    submitted_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="submittedAt")
    """The timestamp when an import job was submitted."""

    message: Optional[str] = UNSET
    """The error message thrown if an import job fails."""


class DicomImportJobSummaryDict(TypedDict):
    job_id: str
    job_name: str
    job_status: JobStatusOrStr
    datastore_id: str
    data_access_role_arn: NotRequired[str]
    ended_at: NotRequired[RFC3339DateTime]
    submitted_at: NotRequired[RFC3339DateTime]
    message: NotRequired[str]
