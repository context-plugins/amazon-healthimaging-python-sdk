from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.lossless_storage_format_datastore_request import LosslessStorageFormatDatastoreRequestOrStr


class DatastoreRequest(SdkBaseModel):
    datastore_name: Optional[str] = Field(default=UNSET, alias="datastoreName")
    """The data store name."""

    client_token: str = Field(alias="clientToken")
    """A unique identifier for API idempotency."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags provided when creating a data store."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The Amazon Resource Name (ARN) assigned to the Key Management Service (KMS) key for accessing encrypted data."""

    lambda_authorizer_arn: Optional[str] = Field(default=UNSET, alias="lambdaAuthorizerArn")
    """The ARN of the authorizer's Lambda function."""

    lossless_storage_format: Optional[LosslessStorageFormatDatastoreRequestOrStr] = Field(
        default=UNSET, alias="losslessStorageFormat"
    )
    """The lossless storage format for the datastore."""


class DatastoreRequestDict(TypedDict):
    datastore_name: NotRequired[str]
    client_token: str
    tags: NotRequired[dict[str, str]]
    kms_key_arn: NotRequired[str]
    lambda_authorizer_arn: NotRequired[str]
    lossless_storage_format: NotRequired[LosslessStorageFormatDatastoreRequestOrStr]
