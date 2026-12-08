from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SortField(str, Enum):
    """The sort field for search criteria."""

    UPDATED_AT = "updatedAt"
    CREATED_AT = "createdAt"
    DICOM_STUDY_DATE_AND_TIME = "DICOMStudyDateAndTime"

    __str__ = str.__str__


SortFieldOrStr: TypeAlias = Annotated[SortField | str, open_enum_validator(SortField)]
