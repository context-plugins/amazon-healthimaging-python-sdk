from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Overrides(SdkBaseModel):
    forced: Optional[bool] = UNSET
    """Providing this parameter will force completion of the CopyImageSet and UpdateImageSetMetadata actions, even if
    metadata is inconsistent at the Patient, Study, and/or Series levels."""


class OverridesDict(TypedDict):
    forced: NotRequired[bool]
