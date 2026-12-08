from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class NotAcceptableException(SdkBaseModel):
    message: str


class NotAcceptableExceptionDict(TypedDict):
    message: str
