from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DicomStudyDateAndTime(SdkBaseModel):
    dicom_study_date: str = Field(alias="DICOMStudyDate")
    """The DICOM study date provided in yyMMdd format."""

    dicom_study_time: Optional[str] = Field(default=UNSET, alias="DICOMStudyTime")
    """The DICOM study time provided in HHmmss.FFFFFF format."""


class DicomStudyDateAndTimeDict(TypedDict):
    dicom_study_date: str
    dicom_study_time: NotRequired[str]
