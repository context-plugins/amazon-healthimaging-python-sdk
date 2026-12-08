from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.image_set_state import ImageSetStateOrStr
from .enums.image_set_workflow_status import ImageSetWorkflowStatusOrStr


class CopyDestinationImageSetProperties(SdkBaseModel):
    image_set_id: str = Field(alias="imageSetId")
    """The image set identifier of the copied image set properties."""

    latest_version_id: str = Field(alias="latestVersionId")
    """The latest version identifier for the destination image set properties."""

    image_set_state: Optional[ImageSetStateOrStr] = Field(default=UNSET, alias="imageSetState")
    """The image set state of the destination image set properties."""

    image_set_workflow_status: Optional[ImageSetWorkflowStatusOrStr] = Field(
        default=UNSET, alias="imageSetWorkflowStatus"
    )
    """The image set workflow status of the destination image set properties."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the destination image set properties were created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The timestamp when the destination image set properties were last updated."""

    image_set_arn: Optional[str] = Field(default=UNSET, alias="imageSetArn")
    """The Amazon Resource Name (ARN) assigned to the destination image set."""


class CopyDestinationImageSetPropertiesDict(TypedDict):
    image_set_id: str
    latest_version_id: str
    image_set_state: NotRequired[ImageSetStateOrStr]
    image_set_workflow_status: NotRequired[ImageSetWorkflowStatusOrStr]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    image_set_arn: NotRequired[str]
