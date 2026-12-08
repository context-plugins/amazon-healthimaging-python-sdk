from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BadRequestException(SdkBaseModel):
    message: str


class BadRequestExceptionDict(TypedDict):
    message: str
