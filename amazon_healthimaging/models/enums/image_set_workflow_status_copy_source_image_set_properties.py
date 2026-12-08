from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ImageSetWorkflowStatusCopySourceImageSetProperties(str, Enum):
    """The workflow status of the copied source image set."""

    CREATED = "CREATED"
    COPIED = "COPIED"
    COPYING = "COPYING"
    COPYING_WITH_READ_ONLY_ACCESS = "COPYING_WITH_READ_ONLY_ACCESS"
    COPY_FAILED = "COPY_FAILED"
    UPDATING = "UPDATING"
    UPDATING_FOR_STUDY_CONSISTENCY = "UPDATING_FOR_STUDY_CONSISTENCY"
    UPDATED = "UPDATED"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETING = "DELETING"
    DELETED = "DELETED"
    IMPORTING = "IMPORTING"
    IMPORTED = "IMPORTED"
    IMPORT_FAILED = "IMPORT_FAILED"

    __str__ = str.__str__


ImageSetWorkflowStatusCopySourceImageSetPropertiesOrStr: TypeAlias = Annotated[
    ImageSetWorkflowStatusCopySourceImageSetProperties | str,
    open_enum_validator(ImageSetWorkflowStatusCopySourceImageSetProperties),
]
