from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LosslessStorageFormatDatastoreRequest(str, Enum):
    """The lossless storage format for the datastore."""

    HTJ2_K = "HTJ2K"
    JPEG_2000_LOSSLESS = "JPEG_2000_LOSSLESS"

    __str__ = str.__str__


LosslessStorageFormatDatastoreRequestOrStr: TypeAlias = Annotated[
    LosslessStorageFormatDatastoreRequest | str, open_enum_validator(LosslessStorageFormatDatastoreRequest)
]
