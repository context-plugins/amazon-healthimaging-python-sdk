from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ImageSetStateVariantEsibld(str, Enum):
    """The image set state."""

    ACTIVE = "ACTIVE"
    LOCKED = "LOCKED"
    DELETED = "DELETED"

    __str__ = str.__str__


ImageSetStateVariantEsibldOrStr: TypeAlias = Annotated[
    ImageSetStateVariantEsibld | str, open_enum_validator(ImageSetStateVariantEsibld)
]
