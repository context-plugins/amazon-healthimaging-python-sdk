from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dicom_import_job_summary import DicomImportJobSummary, DicomImportJobSummaryDict


class ListDicomImportJobsResponse(SdkBaseModel):
    job_summaries: list[DicomImportJobSummary] = Field(alias="jobSummaries")
    """A list of job summaries."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token used to retrieve the list of import jobs on the next page."""


class ListDicomImportJobsResponseDict(TypedDict):
    job_summaries: list[DicomImportJobSummaryDict]
    next_token: NotRequired[str]
