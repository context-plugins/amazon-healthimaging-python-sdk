from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.image_set_state_variant_esibld import ImageSetStateVariantEsibldOrStr
from .enums.image_set_workflow_status_variant_yxjkpu import ImageSetWorkflowStatusVariantYxjkpuOrStr


class UpdateImageSetMetadataResponse(SdkBaseModel):
    datastore_id: str = Field(alias="datastoreId")
    """The data store identifier."""

    image_set_id: str = Field(alias="imageSetId")
    """The image set identifier."""

    latest_version_id: str = Field(alias="latestVersionId")
    """The latest image set version identifier."""

    image_set_state: ImageSetStateVariantEsibldOrStr = Field(alias="imageSetState")
    """The image set state."""

    image_set_workflow_status: Optional[ImageSetWorkflowStatusVariantYxjkpuOrStr] = Field(
        default=UNSET, alias="imageSetWorkflowStatus"
    )
    """The image set workflow status."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp when image set metadata was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The timestamp when image set metadata was updated."""

    message: Optional[str] = UNSET
    """The error message thrown if an update image set metadata action fails."""


class UpdateImageSetMetadataResponseDict(TypedDict):
    datastore_id: str
    image_set_id: str
    latest_version_id: str
    image_set_state: ImageSetStateVariantEsibldOrStr
    image_set_workflow_status: NotRequired[ImageSetWorkflowStatusVariantYxjkpuOrStr]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    message: NotRequired[str]
