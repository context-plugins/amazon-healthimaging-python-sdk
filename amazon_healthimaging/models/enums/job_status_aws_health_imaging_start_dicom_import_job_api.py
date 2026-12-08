from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class JobStatusAwsHealthImagingStartDicomImportJobApi(str, Enum):
    """The import job status."""

    SUBMITTED = "SUBMITTED"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"

    __str__ = str.__str__


JobStatusAwsHealthImagingStartDicomImportJobApiOrStr: TypeAlias = Annotated[
    JobStatusAwsHealthImagingStartDicomImportJobApi | str,
    open_enum_validator(JobStatusAwsHealthImagingStartDicomImportJobApi),
]
