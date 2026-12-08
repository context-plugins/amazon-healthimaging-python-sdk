from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class JobStatusListDicomImportJobs(str, Enum):
    SUBMITTED = "SUBMITTED"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"

    __str__ = str.__str__


JobStatusListDicomImportJobsOrStr: TypeAlias = Annotated[
    JobStatusListDicomImportJobs | str, open_enum_validator(JobStatusListDicomImportJobs)
]
