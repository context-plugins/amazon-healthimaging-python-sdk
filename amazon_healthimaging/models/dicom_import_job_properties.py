from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.job_status import JobStatusOrStr
from .import_configuration import ImportConfiguration, ImportConfigurationDict


class DicomImportJobProperties(SdkBaseModel):
    job_id: str = Field(alias="jobId")
    """The import job identifier."""

    job_name: str = Field(alias="jobName")
    """The import job name."""

    job_status: JobStatusOrStr = Field(alias="jobStatus")
    """The filters for listing import jobs based on status."""

    datastore_id: str = Field(alias="datastoreId")
    """The data store identifier."""

    data_access_role_arn: str = Field(alias="dataAccessRoleArn")
    """The Amazon Resource Name (ARN) that grants permissions to access medical imaging resources."""

    ended_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endedAt")
    """The timestamp for when the import job was ended."""

    submitted_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="submittedAt")
    """The timestamp for when the import job was submitted."""

    input_s3_uri: str = Field(alias="inputS3Uri")
    """The input prefix path for the S3 bucket that contains the DICOM P10 files to be imported."""

    output_s3_uri: str = Field(alias="outputS3Uri")
    """The output prefix of the S3 bucket to upload the results of the DICOM import job."""

    message: Optional[str] = UNSET
    """The error message thrown if an import job fails."""

    import_configuration: Optional[ImportConfiguration] = Field(default=UNSET, alias="importConfiguration")
    """Exactly one member is set."""


class DicomImportJobPropertiesDict(TypedDict):
    job_id: str
    job_name: str
    job_status: JobStatusOrStr
    datastore_id: str
    data_access_role_arn: str
    ended_at: NotRequired[RFC3339DateTime]
    submitted_at: NotRequired[RFC3339DateTime]
    input_s3_uri: str
    output_s3_uri: str
    message: NotRequired[str]
    import_configuration: NotRequired[ImportConfigurationDict]
