from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LosslessStorageFormat(str, Enum):
    """The datastore's lossless storage format."""

    HTJ2_K = "HTJ2K"
    JPEG_2000_LOSSLESS = "JPEG_2000_LOSSLESS"

    __str__ = str.__str__


LosslessStorageFormatOrStr: TypeAlias = Annotated[
    LosslessStorageFormat | str, open_enum_validator(LosslessStorageFormat)
]
