from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StorageTierImageSetsMetadataSummary(str, Enum):
    """The image set's storage tier."""

    FREQUENT_ACCESS = "FREQUENT_ACCESS"
    ARCHIVE_INSTANT_ACCESS = "ARCHIVE_INSTANT_ACCESS"

    __str__ = str.__str__


StorageTierImageSetsMetadataSummaryOrStr: TypeAlias = Annotated[
    StorageTierImageSetsMetadataSummary | str, open_enum_validator(StorageTierImageSetsMetadataSummary)
]
