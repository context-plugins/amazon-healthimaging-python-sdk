from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .dicom_study_date_and_time import DicomStudyDateAndTime, DicomStudyDateAndTimeDict


class SearchByAttributeValue(SdkBaseModel):
    """Exactly one member is set."""

    dicom_patient_id: Optional[str] = Field(default=UNSET, alias="DICOMPatientId")
    """The patient ID input for search."""

    dicom_accession_number: Optional[str] = Field(default=UNSET, alias="DICOMAccessionNumber")
    """The DICOM accession number for search."""

    dicom_study_id: Optional[str] = Field(default=UNSET, alias="DICOMStudyId")
    """The DICOM study ID for search."""

    dicom_study_instance_uid: Optional[str] = Field(default=UNSET, alias="DICOMStudyInstanceUID")
    """The DICOM study instance UID for search."""

    dicom_series_instance_uid: Optional[str] = Field(default=UNSET, alias="DICOMSeriesInstanceUID")
    """The Series Instance UID input for search."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The created at time of the image set provided for search."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The timestamp input for search."""

    dicom_study_date_and_time: Optional[DicomStudyDateAndTime] = Field(default=UNSET, alias="DICOMStudyDateAndTime")
    is_primary: Optional[bool] = Field(default=UNSET, alias="isPrimary")
    """The primary image set flag provided for search."""


class SearchByAttributeValueDict(TypedDict):
    dicom_patient_id: NotRequired[str]
    dicom_accession_number: NotRequired[str]
    dicom_study_id: NotRequired[str]
    dicom_study_instance_uid: NotRequired[str]
    dicom_series_instance_uid: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    dicom_study_date_and_time: NotRequired[DicomStudyDateAndTimeDict]
    is_primary: NotRequired[bool]
