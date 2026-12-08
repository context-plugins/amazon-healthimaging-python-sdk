from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetImageSetMetadataResponse(SdkBaseModel):
    image_set_metadata_blob: str = Field(alias="imageSetMetadataBlob")
    """The blob containing the aggregated metadata information for the image set."""

    content_type: Optional[str] = Field(default=UNSET, alias="contentType")
    """The format in which the study metadata is returned to the customer. Default is text/plain."""

    content_encoding: Optional[str] = Field(default=UNSET, alias="contentEncoding")
    """The compression format in which image set metadata attributes are returned."""


class GetImageSetMetadataResponseDict(TypedDict):
    image_set_metadata_blob: str
    content_type: NotRequired[str]
    content_encoding: NotRequired[str]
