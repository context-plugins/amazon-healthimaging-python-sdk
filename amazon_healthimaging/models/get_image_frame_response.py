from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetImageFrameResponse(SdkBaseModel):
    image_frame_blob: str = Field(alias="imageFrameBlob")
    """The blob containing the aggregated image frame information."""

    content_type: Optional[str] = Field(default=UNSET, alias="contentType")
    """The format in which the image frame information is returned to the customer. Default is application/octet-stream.
    If the stored transfer syntax is 1.2.840.10008.1.2.1, the returned contentType is application/octet-stream. If the
    stored transfer syntax is 1.2.840.10008.1.2.4.50, the returned contentType is image/jpeg. If the stored transfer
    syntax is 1.2.840.10008.1.2.4.91, the returned contentType is image/j2c. If the stored transfer syntax is MPEG2,
    1.2.840.10008.1.2.4.100, 1.2.840.10008.1.2.4.100.1, 1.2.840.10008.1.2.4.101, or 1.2.840.10008.1.2.4.101.1, the
    returned contentType is video/mpeg"""


class GetImageFrameResponseDict(TypedDict):
    image_frame_blob: str
    content_type: NotRequired[str]
