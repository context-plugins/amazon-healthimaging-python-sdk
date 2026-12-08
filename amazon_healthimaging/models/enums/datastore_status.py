from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DatastoreStatus(str, Enum):
    """The data store status."""

    CREATING = "CREATING"
    CREATE_FAILED = "CREATE_FAILED"
    ACTIVE = "ACTIVE"
    DELETING = "DELETING"
    DELETED = "DELETED"

    __str__ = str.__str__


DatastoreStatusOrStr: TypeAlias = Annotated[DatastoreStatus | str, open_enum_validator(DatastoreStatus)]
