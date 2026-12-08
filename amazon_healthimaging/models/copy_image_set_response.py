from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .copy_destination_image_set_properties import (
    CopyDestinationImageSetProperties,
    CopyDestinationImageSetPropertiesDict,
)
from .copy_source_image_set_properties import CopySourceImageSetProperties, CopySourceImageSetPropertiesDict


class CopyImageSetResponse(SdkBaseModel):
    datastore_id: str = Field(alias="datastoreId")
    """The data store identifier."""

    source_image_set_properties: CopySourceImageSetProperties = Field(alias="sourceImageSetProperties")
    destination_image_set_properties: CopyDestinationImageSetProperties = Field(alias="destinationImageSetProperties")


class CopyImageSetResponseDict(TypedDict):
    datastore_id: str
    source_image_set_properties: CopySourceImageSetPropertiesDict
    destination_image_set_properties: CopyDestinationImageSetPropertiesDict
