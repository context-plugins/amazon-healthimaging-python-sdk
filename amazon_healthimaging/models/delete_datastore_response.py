from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.datastore_status import DatastoreStatusOrStr


class DeleteDatastoreResponse(SdkBaseModel):
    datastore_id: str = Field(alias="datastoreId")
    """The data store identifier."""

    datastore_status: DatastoreStatusOrStr = Field(alias="datastoreStatus")
    """The data store status."""


class DeleteDatastoreResponseDict(TypedDict):
    datastore_id: str
    datastore_status: DatastoreStatusOrStr
