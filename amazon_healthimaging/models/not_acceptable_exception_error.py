from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class NotAcceptableExceptionError(SdkBaseModel):
    message: str


class NotAcceptableExceptionErrorDict(TypedDict):
    message: str
