from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BadRequestExceptionError(SdkBaseModel):
    message: str


class BadRequestExceptionErrorDict(TypedDict):
    message: str
