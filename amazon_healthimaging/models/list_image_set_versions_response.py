from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_set_properties import ImageSetProperties, ImageSetPropertiesDict


class ListImageSetVersionsResponse(SdkBaseModel):
    image_set_properties_list: list[ImageSetProperties] = Field(alias="imageSetPropertiesList")
    """Lists all properties associated with an image set."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token used to retrieve the list of image set versions on the next page."""


class ListImageSetVersionsResponseDict(TypedDict):
    image_set_properties_list: list[ImageSetPropertiesDict]
    next_token: NotRequired[str]
