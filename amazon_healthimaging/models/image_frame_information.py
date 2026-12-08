from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ImageFrameInformation(SdkBaseModel):
    image_frame_id: str = Field(alias="imageFrameId")
    """The image frame (pixel data) identifier."""


class ImageFrameInformationDict(TypedDict):
    image_frame_id: str
