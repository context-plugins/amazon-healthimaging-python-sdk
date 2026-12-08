from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ImageSetState(str, Enum):
    """The image set state of the destination image set properties."""

    ACTIVE = "ACTIVE"
    LOCKED = "LOCKED"
    DELETED = "DELETED"

    __str__ = str.__str__


ImageSetStateOrStr: TypeAlias = Annotated[ImageSetState | str, open_enum_validator(ImageSetState)]
