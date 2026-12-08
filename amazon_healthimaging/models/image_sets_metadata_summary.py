from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .dicom_tags import DicomTags, DicomTagsDict
from .enums.storage_tier_image_sets_metadata_summary import StorageTierImageSetsMetadataSummaryOrStr


class ImageSetsMetadataSummary(SdkBaseModel):
    image_set_id: str = Field(alias="imageSetId")
    """The image set identifier."""

    version: Optional[int] = UNSET
    """The image set version."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The time an image set is created. Sample creation date is provided in 1985-04-12T23:20:50.52Z format."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The time an image set was last updated."""

    last_accessed_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastAccessedAt")
    """When the image set was last accessed."""

    storage_tier: Optional[StorageTierImageSetsMetadataSummaryOrStr] = Field(default=UNSET, alias="storageTier")
    """The image set's storage tier."""

    dicom_tags: Optional[DicomTags] = Field(default=UNSET, alias="DICOMTags")
    is_primary: Optional[bool] = Field(default=UNSET, alias="isPrimary")
    """The flag to determine whether the image set is primary or not."""


class ImageSetsMetadataSummaryDict(TypedDict):
    image_set_id: str
    version: NotRequired[int]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    last_accessed_at: NotRequired[RFC3339DateTime]
    storage_tier: NotRequired[StorageTierImageSetsMetadataSummaryOrStr]
    dicom_tags: NotRequired[DicomTagsDict]
    is_primary: NotRequired[bool]
