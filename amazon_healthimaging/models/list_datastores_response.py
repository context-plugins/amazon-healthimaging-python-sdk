from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .datastore_summary import DatastoreSummary, DatastoreSummaryDict


class ListDatastoresResponse(SdkBaseModel):
    datastore_summaries: Optional[list[DatastoreSummary]] = Field(default=UNSET, alias="datastoreSummaries")
    """The list of summaries of data stores."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token used to retrieve the list of data stores on the next page."""


class ListDatastoresResponseDict(TypedDict):
    datastore_summaries: NotRequired[list[DatastoreSummaryDict]]
    next_token: NotRequired[str]
