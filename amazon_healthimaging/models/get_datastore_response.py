from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .datastore_properties import DatastoreProperties, DatastorePropertiesDict


class GetDatastoreResponse(SdkBaseModel):
    datastore_properties: DatastoreProperties = Field(alias="datastoreProperties")


class GetDatastoreResponseDict(TypedDict):
    datastore_properties: DatastorePropertiesDict
