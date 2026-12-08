from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.image_set_state_variant_esibld import ImageSetStateVariantEsibldOrStr
from .enums.image_set_workflow_status_variant_yxjkpu import ImageSetWorkflowStatusVariantYxjkpuOrStr


class DeleteImageSetResponse(SdkBaseModel):
    datastore_id: str = Field(alias="datastoreId")
    """The data store identifier."""

    image_set_id: str = Field(alias="imageSetId")
    """The image set identifier."""

    image_set_state: ImageSetStateVariantEsibldOrStr = Field(alias="imageSetState")
    """The image set state."""

    image_set_workflow_status: ImageSetWorkflowStatusVariantYxjkpuOrStr = Field(alias="imageSetWorkflowStatus")
    """The image set workflow status."""


class DeleteImageSetResponseDict(TypedDict):
    datastore_id: str
    image_set_id: str
    image_set_state: ImageSetStateVariantEsibldOrStr
    image_set_workflow_status: ImageSetWorkflowStatusVariantYxjkpuOrStr
