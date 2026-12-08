from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DatastoreStatusListDatastores(str, Enum):
    CREATING = "CREATING"
    CREATE_FAILED = "CREATE_FAILED"
    ACTIVE = "ACTIVE"
    DELETING = "DELETING"
    DELETED = "DELETED"

    __str__ = str.__str__


DatastoreStatusListDatastoresOrStr: TypeAlias = Annotated[
    DatastoreStatusListDatastores | str, open_enum_validator(DatastoreStatusListDatastores)
]
