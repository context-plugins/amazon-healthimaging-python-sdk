from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.datastore_status import DatastoreStatusOrStr
from .enums.lossless_storage_format import LosslessStorageFormatOrStr


class DatastoreProperties(SdkBaseModel):
    datastore_id: str = Field(alias="datastoreId")
    """The data store identifier."""

    datastore_name: str = Field(alias="datastoreName")
    """The data store name."""

    datastore_status: DatastoreStatusOrStr = Field(alias="datastoreStatus")
    """The data store status."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The Amazon Resource Name (ARN) assigned to the Key Management Service (KMS) key for accessing encrypted data."""

    lambda_authorizer_arn: Optional[str] = Field(default=UNSET, alias="lambdaAuthorizerArn")
    """The ARN of the authorizer's Lambda function."""

    lossless_storage_format: Optional[LosslessStorageFormatOrStr] = Field(default=UNSET, alias="losslessStorageFormat")
    """The datastore's lossless storage format."""

    datastore_arn: Optional[str] = Field(default=UNSET, alias="datastoreArn")
    """The Amazon Resource Name (ARN) for the data store."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the data store was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The timestamp when the data store was last updated."""


class DatastorePropertiesDict(TypedDict):
    datastore_id: str
    datastore_name: str
    datastore_status: DatastoreStatusOrStr
    kms_key_arn: NotRequired[str]
    lambda_authorizer_arn: NotRequired[str]
    lossless_storage_format: NotRequired[LosslessStorageFormatOrStr]
    datastore_arn: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
