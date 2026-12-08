from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.image_set_state_copy_source_image_set_properties import ImageSetStateCopySourceImageSetPropertiesOrStr
from .enums.image_set_workflow_status_copy_source_image_set_properties import (
    ImageSetWorkflowStatusCopySourceImageSetPropertiesOrStr,
)


class CopySourceImageSetProperties(SdkBaseModel):
    image_set_id: str = Field(alias="imageSetId")
    """The image set identifier for the copied source image set."""

    latest_version_id: str = Field(alias="latestVersionId")
    """The latest version identifier for the copied source image set."""

    image_set_state: Optional[ImageSetStateCopySourceImageSetPropertiesOrStr] = Field(
        default=UNSET, alias="imageSetState"
    )
    """The image set state of the copied source image set."""

    image_set_workflow_status: Optional[ImageSetWorkflowStatusCopySourceImageSetPropertiesOrStr] = Field(
        default=UNSET, alias="imageSetWorkflowStatus"
    )
    """The workflow status of the copied source image set."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the source image set properties were created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The timestamp when the source image set properties were updated."""

    image_set_arn: Optional[str] = Field(default=UNSET, alias="imageSetArn")
    """The Amazon Resource Name (ARN) assigned to the source image set."""


class CopySourceImageSetPropertiesDict(TypedDict):
    image_set_id: str
    latest_version_id: str
    image_set_state: NotRequired[ImageSetStateCopySourceImageSetPropertiesOrStr]
    image_set_workflow_status: NotRequired[ImageSetWorkflowStatusCopySourceImageSetPropertiesOrStr]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    image_set_arn: NotRequired[str]
