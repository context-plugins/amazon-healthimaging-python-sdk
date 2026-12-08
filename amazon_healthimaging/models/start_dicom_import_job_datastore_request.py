from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .import_configuration import ImportConfiguration, ImportConfigurationDict


class StartDicomImportJobDatastoreRequest(SdkBaseModel):
    job_name: Optional[str] = Field(default=UNSET, alias="jobName")
    """The import job name."""

    data_access_role_arn: str = Field(alias="dataAccessRoleArn")
    """The Amazon Resource Name (ARN) of the IAM role that grants permission to access medical imaging resources."""

    client_token: str = Field(alias="clientToken")
    """A unique identifier for API idempotency."""

    input_s3_uri: str = Field(alias="inputS3Uri")
    """The input prefix path for the S3 bucket that contains the DICOM files to be imported."""

    output_s3_uri: str = Field(alias="outputS3Uri")
    """The output prefix of the S3 bucket to upload the results of the DICOM import job."""

    input_owner_account_id: Optional[str] = Field(default=UNSET, alias="inputOwnerAccountId")
    """The account ID of the source S3 bucket owner."""

    import_configuration: Optional[ImportConfiguration] = Field(default=UNSET, alias="importConfiguration")
    """Exactly one member is set."""


class StartDicomImportJobDatastoreRequestDict(TypedDict):
    job_name: NotRequired[str]
    data_access_role_arn: str
    client_token: str
    input_s3_uri: str
    output_s3_uri: str
    input_owner_account_id: NotRequired[str]
    import_configuration: NotRequired[ImportConfigurationDict]
