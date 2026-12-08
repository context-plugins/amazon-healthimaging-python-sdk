from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MetadataCopies(SdkBaseModel):
    copiable_attributes: str = Field(alias="copiableAttributes")
    """The JSON string used to specify a subset of SOP Instances to copy from source to destination image set."""


class MetadataCopiesDict(TypedDict):
    copiable_attributes: str
