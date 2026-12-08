from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.image_set_state_variant_esibld import ImageSetStateVariantEsibldOrStr
from .enums.image_set_workflow_status_variant_yxjkpu import ImageSetWorkflowStatusVariantYxjkpuOrStr
from .overrides import Overrides, OverridesDict


class ImageSetProperties(SdkBaseModel):
    image_set_id: str = Field(alias="imageSetId")
    """The image set identifier."""

    version_id: str = Field(alias="versionId")
    """The image set version identifier."""

    image_set_state: ImageSetStateVariantEsibldOrStr = Field(alias="imageSetState")
    """The image set state."""

    image_set_workflow_status: Optional[ImageSetWorkflowStatusVariantYxjkpuOrStr] = Field(
        default=UNSET, alias="ImageSetWorkflowStatus"
    )
    """The image set workflow status."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the image set properties were created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The timestamp when the image set properties were updated."""

    deleted_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="deletedAt")
    """The timestamp when the image set properties were deleted."""

    message: Optional[str] = UNSET
    """The error message thrown if an image set action fails."""

    overrides: Optional[Overrides] = UNSET
    is_primary: Optional[bool] = Field(default=UNSET, alias="isPrimary")
    """The flag to determine whether the image set is primary or not."""


class ImageSetPropertiesDict(TypedDict):
    image_set_id: str
    version_id: str
    image_set_state: ImageSetStateVariantEsibldOrStr
    image_set_workflow_status: NotRequired[ImageSetWorkflowStatusVariantYxjkpuOrStr]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    deleted_at: NotRequired[RFC3339DateTime]
    message: NotRequired[str]
    overrides: NotRequired[OverridesDict]
    is_primary: NotRequired[bool]
