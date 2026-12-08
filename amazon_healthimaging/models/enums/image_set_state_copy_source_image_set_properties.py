from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ImageSetStateCopySourceImageSetProperties(str, Enum):
    """The image set state of the copied source image set."""

    ACTIVE = "ACTIVE"
    LOCKED = "LOCKED"
    DELETED = "DELETED"

    __str__ = str.__str__


ImageSetStateCopySourceImageSetPropertiesOrStr: TypeAlias = Annotated[
    ImageSetStateCopySourceImageSetProperties | str, open_enum_validator(ImageSetStateCopySourceImageSetProperties)
]
