from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .copy_destination_image_set import CopyDestinationImageSet, CopyDestinationImageSetDict
from .copy_source_image_set_information import CopySourceImageSetInformation, CopySourceImageSetInformationDict


class CopyImageSetInformation(SdkBaseModel):
    source_image_set: CopySourceImageSetInformation = Field(alias="sourceImageSet")
    destination_image_set: Optional[CopyDestinationImageSet] = Field(default=UNSET, alias="destinationImageSet")


class CopyImageSetInformationDict(TypedDict):
    source_image_set: CopySourceImageSetInformationDict
    destination_image_set: NotRequired[CopyDestinationImageSetDict]
