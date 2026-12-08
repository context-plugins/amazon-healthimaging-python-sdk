from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StorageTier(str, Enum):
    """The storage tier of the image set."""

    FREQUENT_ACCESS = "FREQUENT_ACCESS"
    ARCHIVE_INSTANT_ACCESS = "ARCHIVE_INSTANT_ACCESS"

    __str__ = str.__str__


StorageTierOrStr: TypeAlias = Annotated[StorageTier | str, open_enum_validator(StorageTier)]
