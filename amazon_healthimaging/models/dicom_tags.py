from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DicomTags(SdkBaseModel):
    dicom_patient_id: Optional[str] = Field(default=UNSET, alias="DICOMPatientId")
    """The unique identifier for a patient in a DICOM Study."""

    dicom_patient_name: Optional[str] = Field(default=UNSET, alias="DICOMPatientName")
    """The patient name."""

    dicom_patient_birth_date: Optional[str] = Field(default=UNSET, alias="DICOMPatientBirthDate")
    """The patient birth date."""

    dicom_patient_sex: Optional[str] = Field(default=UNSET, alias="DICOMPatientSex")
    """The patient sex."""

    dicom_study_instance_uid: Optional[str] = Field(default=UNSET, alias="DICOMStudyInstanceUID")
    """The DICOM provided identifier for the Study Instance UID."""

    dicom_study_id: Optional[str] = Field(default=UNSET, alias="DICOMStudyId")
    """The DICOM provided identifier for the Study ID."""

    dicom_study_description: Optional[str] = Field(default=UNSET, alias="DICOMStudyDescription")
    """The DICOM provided Study Description."""

    dicom_number_of_study_related_series: Optional[int] = Field(default=UNSET, alias="DICOMNumberOfStudyRelatedSeries")
    """The total number of series in the DICOM study."""

    dicom_number_of_study_related_instances: Optional[int] = Field(
        default=UNSET, alias="DICOMNumberOfStudyRelatedInstances"
    )
    """The total number of instances in the DICOM study."""

    dicom_accession_number: Optional[str] = Field(default=UNSET, alias="DICOMAccessionNumber")
    """The accession number for the DICOM study."""

    dicom_series_instance_uid: Optional[str] = Field(default=UNSET, alias="DICOMSeriesInstanceUID")
    """The DICOM provided identifier for the Series Instance UID."""

    dicom_series_modality: Optional[str] = Field(default=UNSET, alias="DICOMSeriesModality")
    """The DICOM provided identifier for the series Modality."""

    dicom_series_body_part: Optional[str] = Field(default=UNSET, alias="DICOMSeriesBodyPart")
    """The DICOM provided identifier for the series Body Part Examined."""

    dicom_series_number: Optional[int] = Field(default=UNSET, alias="DICOMSeriesNumber")
    """The DICOM provided identifier for the Series Number."""

    dicom_study_date: Optional[str] = Field(default=UNSET, alias="DICOMStudyDate")
    """The study date."""

    dicom_study_time: Optional[str] = Field(default=UNSET, alias="DICOMStudyTime")
    """The study time."""


class DicomTagsDict(TypedDict):
    dicom_patient_id: NotRequired[str]
    dicom_patient_name: NotRequired[str]
    dicom_patient_birth_date: NotRequired[str]
    dicom_patient_sex: NotRequired[str]
    dicom_study_instance_uid: NotRequired[str]
    dicom_study_id: NotRequired[str]
    dicom_study_description: NotRequired[str]
    dicom_number_of_study_related_series: NotRequired[int]
    dicom_number_of_study_related_instances: NotRequired[int]
    dicom_accession_number: NotRequired[str]
    dicom_series_instance_uid: NotRequired[str]
    dicom_series_modality: NotRequired[str]
    dicom_series_body_part: NotRequired[str]
    dicom_series_number: NotRequired[int]
    dicom_study_date: NotRequired[str]
    dicom_study_time: NotRequired[str]
