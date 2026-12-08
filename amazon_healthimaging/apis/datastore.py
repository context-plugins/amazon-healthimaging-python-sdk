from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.copy_image_set_error import CopyImageSetErrorBody, copy_image_set_error_mapper
from ..errors.create_datastore_error import CreateDatastoreErrorBody, create_datastore_error_mapper
from ..errors.delete_datastore_error import DeleteDatastoreErrorBody, delete_datastore_error_mapper
from ..errors.delete_image_set_error import DeleteImageSetErrorBody, delete_image_set_error_mapper
from ..errors.get_datastore_error import GetDatastoreErrorBody, get_datastore_error_mapper
from ..errors.get_image_frame_error import GetImageFrameErrorBody, get_image_frame_error_mapper
from ..errors.get_image_set_error import GetImageSetErrorBody, get_image_set_error_mapper
from ..errors.get_image_set_metadata_error import GetImageSetMetadataErrorBody, get_image_set_metadata_error_mapper
from ..errors.list_datastores_error import ListDatastoresErrorBody, list_datastores_error_mapper
from ..errors.list_image_set_versions_error import ListImageSetVersionsErrorBody, list_image_set_versions_error_mapper
from ..errors.search_image_sets_error import SearchImageSetsErrorBody, search_image_sets_error_mapper
from ..errors.update_image_set_metadata_error import (
    UpdateImageSetMetadataErrorBody,
    update_image_set_metadata_error_mapper,
)
from ..models.copy_image_set_information import CopyImageSetInformation, CopyImageSetInformationDict
from ..models.copy_image_set_response import CopyImageSetResponse
from ..models.create_datastore_response import CreateDatastoreResponse
from ..models.datastore_request import DatastoreRequest, DatastoreRequestDict
from ..models.delete_datastore_response import DeleteDatastoreResponse
from ..models.delete_image_set_response import DeleteImageSetResponse
from ..models.enums.datastore_status_list_datastores import DatastoreStatusListDatastoresOrStr
from ..models.get_datastore_response import GetDatastoreResponse
from ..models.get_image_frame_response import GetImageFrameResponse
from ..models.get_image_set_metadata_response import GetImageSetMetadataResponse
from ..models.get_image_set_response import GetImageSetResponse
from ..models.image_frame_information import ImageFrameInformation, ImageFrameInformationDict
from ..models.list_datastores_response import ListDatastoresResponse
from ..models.list_image_set_versions_response import ListImageSetVersionsResponse
from ..models.metadata_updates import MetadataUpdates, MetadataUpdatesDict
from ..models.search_criteria import SearchCriteria, SearchCriteriaDict
from ..models.search_image_sets_response import SearchImageSetsResponse
from ..models.update_image_set_metadata_response import UpdateImageSetMetadataResponse
from ..server.server import Server


class Datastore:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DatastoreWithRawResponse(client, server, auth)

    def copy_image_set(
        self,
        datastore_id: str,
        source_image_set_id: str,
        *,
        force: bool | None = None,
        promote_to_primary: bool | None = None,
        body: CopyImageSetInformation | CopyImageSetInformationDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CopyImageSetResponse:
        """Copy an image set.

        Args:
            datastore_id: The data store identifier.
            source_image_set_id: The source image set identifier.
            force: Providing this parameter will force completion of the CopyImageSet operation, even if there are
                inconsistent Patient, Study, and/or Series level metadata elements between the sourceImageSet and
                destinationImageSet.
            promote_to_primary: Providing this parameter will configure the CopyImageSet operation to promote the given
                image set to the primary DICOM hierarchy. If successful, a new primary image set ID will be returned as
                the destination image set.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.copy_image_set(
                datastore_id,
                source_image_set_id,
                force=force,
                promote_to_primary=promote_to_primary,
                body=body,
                request_options=request_options,
            ),
        )

    def create_datastore(
        self,
        *,
        body: DatastoreRequest | DatastoreRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDatastoreResponse:
        """Create a data store.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_datastore(body=body, request_options=request_options))

    def delete_datastore(
        self, datastore_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteDatastoreResponse:
        """Delete a data store. Before a data store can be deleted, you must first delete all image sets within it.

        Args:
            datastore_id: The data store identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.delete_datastore(datastore_id, request_options=request_options))

    def delete_image_set(
        self, datastore_id: str, image_set_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteImageSetResponse:
        """Delete an image set.

        Args:
            datastore_id: The data store identifier.
            image_set_id: The image set identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_image_set(datastore_id, image_set_id, request_options=request_options)
        )

    def get_datastore(
        self, datastore_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetDatastoreResponse:
        """Get data store properties.

        Args:
            datastore_id: The data store identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_datastore(datastore_id, request_options=request_options))

    def get_image_frame(
        self,
        datastore_id: str,
        image_set_id: str,
        *,
        body: ImageFrameInformation | ImageFrameInformationDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetImageFrameResponse:
        """Get an image frame (pixel data) for an image set.

        Args:
            datastore_id: The data store identifier.
            image_set_id: The image set identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException; ValidationException ConflictException
                InternalServerException NotAcceptableException ResourceNotFoundException ThrottlingException ``error``
                is ``BadRequestException | AccessDeniedException | ResourceNotFoundException | NotAcceptableException |
                ConflictException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_image_frame(
                datastore_id, image_set_id, body=body, request_options=request_options
            ),
        )

    def get_image_set(
        self,
        datastore_id: str,
        image_set_id: str,
        *,
        version: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetImageSetResponse:
        """Get image set properties.

        Args:
            datastore_id: The data store identifier.
            image_set_id: The image set identifier.
            version: The image set version identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_image_set(
                datastore_id, image_set_id, version=version, request_options=request_options
            ),
        )

    def get_image_set_metadata(
        self,
        datastore_id: str,
        image_set_id: str,
        *,
        version: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetImageSetMetadataResponse:
        """Get metadata attributes for an image set.

        Args:
            datastore_id: The data store identifier.
            image_set_id: The image set identifier.
            version: The image set version identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_image_set_metadata(
                datastore_id, image_set_id, version=version, request_options=request_options
            ),
        )

    def list_datastores(
        self,
        *,
        datastore_status: DatastoreStatusListDatastoresOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDatastoresResponse:
        """List data stores.

        Args:
            datastore_status: The data store status.
            next_token: The pagination token used to request the list of data stores on the next page.
            max_results: Valid Range: Minimum value of 1. Maximum value of 50.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_datastores(
                datastore_status=datastore_status,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def list_image_set_versions(
        self,
        datastore_id: str,
        image_set_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListImageSetVersionsResponse:
        """List image set versions.

        Args:
            datastore_id: The data store identifier.
            image_set_id: The image set identifier.
            next_token: The pagination token used to request the list of image set versions on the next page.
            max_results: The max results count.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_image_set_versions(
                datastore_id,
                image_set_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def search_image_sets(
        self,
        datastore_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: SearchCriteria | SearchCriteriaDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SearchImageSetsResponse:
        """Search image sets based on defined input attributes. SearchImageSets accepts a single search query parameter
        and returns a paginated response of all image sets that have the matching criteria. All date range queries must
        be input as (lowerBound, upperBound). By default, SearchImageSets uses the updatedAt field for sorting in
        descending order from newest to oldest.

        Args:
            datastore_id: The identifier of the data store where the image sets reside.
            max_results: The maximum number of results that can be returned in a search.
            next_token: The token used for pagination of results returned in the response. Use the token returned from
                the previous request to continue results where the previous request ended.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.search_image_sets(
                datastore_id, max_results=max_results, next_token=next_token, body=body, request_options=request_options
            ),
        )

    def update_image_set_metadata(
        self,
        datastore_id: str,
        image_set_id: str,
        latest_version: str,
        *,
        force: bool | None = None,
        include_study_image_sets: bool | None = None,
        body: MetadataUpdates | MetadataUpdatesDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateImageSetMetadataResponse:
        """Update image set metadata attributes.

        Args:
            datastore_id: The data store identifier.
            image_set_id: The image set identifier.
            latest_version: The latest image set version identifier.
            force: Setting this flag will force the UpdateImageSetMetadata operation for the following attributes:
                Tag.StudyInstanceUID, Tag.SeriesInstanceUID, Tag.SOPInstanceUID, and Tag.StudyID Adding, removing, or
                updating private tags for an individual SOP Instance
            include_study_image_sets: Flag to apply the metadata updates to all image sets in the same Study as the
                requested image set ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_image_set_metadata(
                datastore_id,
                image_set_id,
                latest_version,
                force=force,
                include_study_image_sets=include_study_image_sets,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> DatastoreWithRawResponse:
        return self._with_raw_response


class AsyncDatastore:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDatastoreWithRawResponse(client, server, auth)

    async def copy_image_set(
        self,
        datastore_id: str,
        source_image_set_id: str,
        *,
        force: bool | None = None,
        promote_to_primary: bool | None = None,
        body: CopyImageSetInformation | CopyImageSetInformationDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CopyImageSetResponse:
        """Copy an image set.

        Args:
            datastore_id: The data store identifier.
            source_image_set_id: The source image set identifier.
            force: Providing this parameter will force completion of the CopyImageSet operation, even if there are
                inconsistent Patient, Study, and/or Series level metadata elements between the sourceImageSet and
                destinationImageSet.
            promote_to_primary: Providing this parameter will configure the CopyImageSet operation to promote the given
                image set to the primary DICOM hierarchy. If successful, a new primary image set ID will be returned as
                the destination image set.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.copy_image_set(
                datastore_id,
                source_image_set_id,
                force=force,
                promote_to_primary=promote_to_primary,
                body=body,
                request_options=request_options,
            ),
        )

    async def create_datastore(
        self,
        *,
        body: DatastoreRequest | DatastoreRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDatastoreResponse:
        """Create a data store.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_datastore(body=body, request_options=request_options))

    async def delete_datastore(
        self, datastore_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteDatastoreResponse:
        """Delete a data store. Before a data store can be deleted, you must first delete all image sets within it.

        Args:
            datastore_id: The data store identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.delete_datastore(datastore_id, request_options=request_options))

    async def delete_image_set(
        self, datastore_id: str, image_set_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeleteImageSetResponse:
        """Delete an image set.

        Args:
            datastore_id: The data store identifier.
            image_set_id: The image set identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_image_set(datastore_id, image_set_id, request_options=request_options)
        )

    async def get_datastore(
        self, datastore_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetDatastoreResponse:
        """Get data store properties.

        Args:
            datastore_id: The data store identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_datastore(datastore_id, request_options=request_options))

    async def get_image_frame(
        self,
        datastore_id: str,
        image_set_id: str,
        *,
        body: ImageFrameInformation | ImageFrameInformationDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetImageFrameResponse:
        """Get an image frame (pixel data) for an image set.

        Args:
            datastore_id: The data store identifier.
            image_set_id: The image set identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException; ValidationException ConflictException
                InternalServerException NotAcceptableException ResourceNotFoundException ThrottlingException ``error``
                is ``BadRequestException | AccessDeniedException | ResourceNotFoundException | NotAcceptableException |
                ConflictException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_image_frame(
                datastore_id, image_set_id, body=body, request_options=request_options
            ),
        )

    async def get_image_set(
        self,
        datastore_id: str,
        image_set_id: str,
        *,
        version: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetImageSetResponse:
        """Get image set properties.

        Args:
            datastore_id: The data store identifier.
            image_set_id: The image set identifier.
            version: The image set version identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_image_set(
                datastore_id, image_set_id, version=version, request_options=request_options
            ),
        )

    async def get_image_set_metadata(
        self,
        datastore_id: str,
        image_set_id: str,
        *,
        version: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetImageSetMetadataResponse:
        """Get metadata attributes for an image set.

        Args:
            datastore_id: The data store identifier.
            image_set_id: The image set identifier.
            version: The image set version identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_image_set_metadata(
                datastore_id, image_set_id, version=version, request_options=request_options
            ),
        )

    async def list_datastores(
        self,
        *,
        datastore_status: DatastoreStatusListDatastoresOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDatastoresResponse:
        """List data stores.

        Args:
            datastore_status: The data store status.
            next_token: The pagination token used to request the list of data stores on the next page.
            max_results: Valid Range: Minimum value of 1. Maximum value of 50.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_datastores(
                datastore_status=datastore_status,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def list_image_set_versions(
        self,
        datastore_id: str,
        image_set_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListImageSetVersionsResponse:
        """List image set versions.

        Args:
            datastore_id: The data store identifier.
            image_set_id: The image set identifier.
            next_token: The pagination token used to request the list of image set versions on the next page.
            max_results: The max results count.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_image_set_versions(
                datastore_id,
                image_set_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def search_image_sets(
        self,
        datastore_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: SearchCriteria | SearchCriteriaDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SearchImageSetsResponse:
        """Search image sets based on defined input attributes. SearchImageSets accepts a single search query parameter
        and returns a paginated response of all image sets that have the matching criteria. All date range queries must
        be input as (lowerBound, upperBound). By default, SearchImageSets uses the updatedAt field for sorting in
        descending order from newest to oldest.

        Args:
            datastore_id: The identifier of the data store where the image sets reside.
            max_results: The maximum number of results that can be returned in a search.
            next_token: The token used for pagination of results returned in the response. Use the token returned from
                the previous request to continue results where the previous request ended.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.search_image_sets(
                datastore_id, max_results=max_results, next_token=next_token, body=body, request_options=request_options
            ),
        )

    async def update_image_set_metadata(
        self,
        datastore_id: str,
        image_set_id: str,
        latest_version: str,
        *,
        force: bool | None = None,
        include_study_image_sets: bool | None = None,
        body: MetadataUpdates | MetadataUpdatesDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateImageSetMetadataResponse:
        """Update image set metadata attributes.

        Args:
            datastore_id: The data store identifier.
            image_set_id: The image set identifier.
            latest_version: The latest image set version identifier.
            force: Setting this flag will force the UpdateImageSetMetadata operation for the following attributes:
                Tag.StudyInstanceUID, Tag.SeriesInstanceUID, Tag.SOPInstanceUID, and Tag.StudyID Adding, removing, or
                updating private tags for an individual SOP Instance
            include_study_image_sets: Flag to apply the metadata updates to all image sets in the same Study as the
                requested image set ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``ValidationException
                | ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ConflictException
                | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_image_set_metadata(
                datastore_id,
                image_set_id,
                latest_version,
                force=force,
                include_study_image_sets=include_study_image_sets,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDatastoreWithRawResponse:
        return self._with_raw_response


class DatastoreWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def copy_image_set(
        self,
        datastore_id: str,
        source_image_set_id: str,
        *,
        force: bool | None = None,
        promote_to_primary: bool | None = None,
        body: CopyImageSetInformation | CopyImageSetInformationDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CopyImageSetResponse, CopyImageSetErrorBody]:
        """Copy an image set.

        Args:
            datastore_id: The data store identifier.
            source_image_set_id: The source image set identifier.
            force: Providing this parameter will force completion of the CopyImageSet operation, even if there are
                inconsistent Patient, Study, and/or Series level metadata elements between the sourceImageSet and
                destinationImageSet.
            promote_to_primary: Providing this parameter will configure the CopyImageSet operation to promote the given
                image set to the primary DICOM hierarchy. If successful, a new primary image set ID will be returned as
                the destination image set.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/datastore/{datastoreId}/imageSet/{sourceImageSetId}/copyImageSet"),
            path_params=[param[str]("datastoreId", datastore_id), param[str]("sourceImageSetId", source_image_set_id)],
            query_params=[
                param[bool | None]("force", force),
                param[bool | None]("promoteToPrimary", promote_to_primary),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CopyImageSetInformation | CopyImageSetInformationDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CopyImageSetResponse],
            error_mapper=copy_image_set_error_mapper,
            request_options=request_options,
        )

    def create_datastore(
        self,
        *,
        body: DatastoreRequest | DatastoreRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDatastoreResponse, CreateDatastoreErrorBody]:
        """Create a data store.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/datastore"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DatastoreRequest | DatastoreRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDatastoreResponse],
            error_mapper=create_datastore_error_mapper,
            request_options=request_options,
        )

    def delete_datastore(
        self, datastore_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteDatastoreResponse, DeleteDatastoreErrorBody]:
        """Delete a data store. Before a data store can be deleted, you must first delete all image sets within it.

        Args:
            datastore_id: The data store identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/datastore/{datastoreId}"),
            path_params=[param[str]("datastoreId", datastore_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteDatastoreResponse],
            error_mapper=delete_datastore_error_mapper,
            request_options=request_options,
        )

    def delete_image_set(
        self, datastore_id: str, image_set_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteImageSetResponse, DeleteImageSetErrorBody]:
        """Delete an image set.

        Args:
            datastore_id: The data store identifier.
            image_set_id: The image set identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/datastore/{datastoreId}/imageSet/{imageSetId}/deleteImageSet"),
            path_params=[param[str]("datastoreId", datastore_id), param[str]("imageSetId", image_set_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteImageSetResponse],
            error_mapper=delete_image_set_error_mapper,
            request_options=request_options,
        )

    def get_datastore(
        self, datastore_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetDatastoreResponse, GetDatastoreErrorBody]:
        """Get data store properties.

        Args:
            datastore_id: The data store identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/datastore/{datastoreId}"),
            path_params=[param[str]("datastoreId", datastore_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDatastoreResponse],
            error_mapper=get_datastore_error_mapper,
            request_options=request_options,
        )

    def get_image_frame(
        self,
        datastore_id: str,
        image_set_id: str,
        *,
        body: ImageFrameInformation | ImageFrameInformationDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetImageFrameResponse, GetImageFrameErrorBody]:
        """Get an image frame (pixel data) for an image set.

        Args:
            datastore_id: The data store identifier.
            image_set_id: The image set identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/datastore/{datastoreId}/imageSet/{imageSetId}/getImageFrame"),
            path_params=[param[str]("datastoreId", datastore_id), param[str]("imageSetId", image_set_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ImageFrameInformation | ImageFrameInformationDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetImageFrameResponse],
            error_mapper=get_image_frame_error_mapper,
            request_options=request_options,
        )

    def get_image_set(
        self,
        datastore_id: str,
        image_set_id: str,
        *,
        version: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetImageSetResponse, GetImageSetErrorBody]:
        """Get image set properties.

        Args:
            datastore_id: The data store identifier.
            image_set_id: The image set identifier.
            version: The image set version identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/datastore/{datastoreId}/imageSet/{imageSetId}/getImageSet"),
            path_params=[param[str]("datastoreId", datastore_id), param[str]("imageSetId", image_set_id)],
            query_params=[param[str | None]("version", version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetImageSetResponse],
            error_mapper=get_image_set_error_mapper,
            request_options=request_options,
        )

    def get_image_set_metadata(
        self,
        datastore_id: str,
        image_set_id: str,
        *,
        version: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetImageSetMetadataResponse, GetImageSetMetadataErrorBody]:
        """Get metadata attributes for an image set.

        Args:
            datastore_id: The data store identifier.
            image_set_id: The image set identifier.
            version: The image set version identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/datastore/{datastoreId}/imageSet/{imageSetId}/getImageSetMetadata"),
            path_params=[param[str]("datastoreId", datastore_id), param[str]("imageSetId", image_set_id)],
            query_params=[param[str | None]("version", version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetImageSetMetadataResponse],
            error_mapper=get_image_set_metadata_error_mapper,
            request_options=request_options,
        )

    def list_datastores(
        self,
        *,
        datastore_status: DatastoreStatusListDatastoresOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDatastoresResponse, ListDatastoresErrorBody]:
        """List data stores.

        Args:
            datastore_status: The data store status.
            next_token: The pagination token used to request the list of data stores on the next page.
            max_results: Valid Range: Minimum value of 1. Maximum value of 50.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/datastore"),
            query_params=[
                param[DatastoreStatusListDatastoresOrStr | None]("datastoreStatus", datastore_status),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDatastoresResponse],
            error_mapper=list_datastores_error_mapper,
            request_options=request_options,
        )

    def list_image_set_versions(
        self,
        datastore_id: str,
        image_set_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListImageSetVersionsResponse, ListImageSetVersionsErrorBody]:
        """List image set versions.

        Args:
            datastore_id: The data store identifier.
            image_set_id: The image set identifier.
            next_token: The pagination token used to request the list of image set versions on the next page.
            max_results: The max results count.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/datastore/{datastoreId}/imageSet/{imageSetId}/listImageSetVersions"),
            path_params=[param[str]("datastoreId", datastore_id), param[str]("imageSetId", image_set_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListImageSetVersionsResponse],
            error_mapper=list_image_set_versions_error_mapper,
            request_options=request_options,
        )

    def search_image_sets(
        self,
        datastore_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: SearchCriteria | SearchCriteriaDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchImageSetsResponse, SearchImageSetsErrorBody]:
        """Search image sets based on defined input attributes. SearchImageSets accepts a single search query parameter
        and returns a paginated response of all image sets that have the matching criteria. All date range queries must
        be input as (lowerBound, upperBound). By default, SearchImageSets uses the updatedAt field for sorting in
        descending order from newest to oldest.

        Args:
            datastore_id: The identifier of the data store where the image sets reside.
            max_results: The maximum number of results that can be returned in a search.
            next_token: The token used for pagination of results returned in the response. Use the token returned from
                the previous request to continue results where the previous request ended.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/datastore/{datastoreId}/searchImageSets"),
            path_params=[param[str]("datastoreId", datastore_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SearchCriteria | SearchCriteriaDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SearchImageSetsResponse],
            error_mapper=search_image_sets_error_mapper,
            request_options=request_options,
        )

    def update_image_set_metadata(
        self,
        datastore_id: str,
        image_set_id: str,
        latest_version: str,
        *,
        force: bool | None = None,
        include_study_image_sets: bool | None = None,
        body: MetadataUpdates | MetadataUpdatesDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateImageSetMetadataResponse, UpdateImageSetMetadataErrorBody]:
        """Update image set metadata attributes.

        Args:
            datastore_id: The data store identifier.
            image_set_id: The image set identifier.
            latest_version: The latest image set version identifier.
            force: Setting this flag will force the UpdateImageSetMetadata operation for the following attributes:
                Tag.StudyInstanceUID, Tag.SeriesInstanceUID, Tag.SOPInstanceUID, and Tag.StudyID Adding, removing, or
                updating private tags for an individual SOP Instance
            include_study_image_sets: Flag to apply the metadata updates to all image sets in the same Study as the
                requested image set ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/datastore/{datastoreId}/imageSet/{imageSetId}/updateImageSetMetadata"),
            path_params=[param[str]("datastoreId", datastore_id), param[str]("imageSetId", image_set_id)],
            query_params=[
                param[str]("latestVersion", latest_version),
                param[bool | None]("force", force),
                param[bool | None]("includeStudyImageSets", include_study_image_sets),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MetadataUpdates | MetadataUpdatesDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateImageSetMetadataResponse],
            error_mapper=update_image_set_metadata_error_mapper,
            request_options=request_options,
        )


class AsyncDatastoreWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def copy_image_set(
        self,
        datastore_id: str,
        source_image_set_id: str,
        *,
        force: bool | None = None,
        promote_to_primary: bool | None = None,
        body: CopyImageSetInformation | CopyImageSetInformationDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CopyImageSetResponse, CopyImageSetErrorBody]:
        """Copy an image set.

        Args:
            datastore_id: The data store identifier.
            source_image_set_id: The source image set identifier.
            force: Providing this parameter will force completion of the CopyImageSet operation, even if there are
                inconsistent Patient, Study, and/or Series level metadata elements between the sourceImageSet and
                destinationImageSet.
            promote_to_primary: Providing this parameter will configure the CopyImageSet operation to promote the given
                image set to the primary DICOM hierarchy. If successful, a new primary image set ID will be returned as
                the destination image set.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/datastore/{datastoreId}/imageSet/{sourceImageSetId}/copyImageSet"),
            path_params=[param[str]("datastoreId", datastore_id), param[str]("sourceImageSetId", source_image_set_id)],
            query_params=[
                param[bool | None]("force", force),
                param[bool | None]("promoteToPrimary", promote_to_primary),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CopyImageSetInformation | CopyImageSetInformationDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CopyImageSetResponse],
            error_mapper=copy_image_set_error_mapper,
            request_options=request_options,
        )

    async def create_datastore(
        self,
        *,
        body: DatastoreRequest | DatastoreRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDatastoreResponse, CreateDatastoreErrorBody]:
        """Create a data store.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/datastore"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DatastoreRequest | DatastoreRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDatastoreResponse],
            error_mapper=create_datastore_error_mapper,
            request_options=request_options,
        )

    async def delete_datastore(
        self, datastore_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteDatastoreResponse, DeleteDatastoreErrorBody]:
        """Delete a data store. Before a data store can be deleted, you must first delete all image sets within it.

        Args:
            datastore_id: The data store identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/datastore/{datastoreId}"),
            path_params=[param[str]("datastoreId", datastore_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteDatastoreResponse],
            error_mapper=delete_datastore_error_mapper,
            request_options=request_options,
        )

    async def delete_image_set(
        self, datastore_id: str, image_set_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteImageSetResponse, DeleteImageSetErrorBody]:
        """Delete an image set.

        Args:
            datastore_id: The data store identifier.
            image_set_id: The image set identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/datastore/{datastoreId}/imageSet/{imageSetId}/deleteImageSet"),
            path_params=[param[str]("datastoreId", datastore_id), param[str]("imageSetId", image_set_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteImageSetResponse],
            error_mapper=delete_image_set_error_mapper,
            request_options=request_options,
        )

    async def get_datastore(
        self, datastore_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetDatastoreResponse, GetDatastoreErrorBody]:
        """Get data store properties.

        Args:
            datastore_id: The data store identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/datastore/{datastoreId}"),
            path_params=[param[str]("datastoreId", datastore_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDatastoreResponse],
            error_mapper=get_datastore_error_mapper,
            request_options=request_options,
        )

    async def get_image_frame(
        self,
        datastore_id: str,
        image_set_id: str,
        *,
        body: ImageFrameInformation | ImageFrameInformationDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetImageFrameResponse, GetImageFrameErrorBody]:
        """Get an image frame (pixel data) for an image set.

        Args:
            datastore_id: The data store identifier.
            image_set_id: The image set identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/datastore/{datastoreId}/imageSet/{imageSetId}/getImageFrame"),
            path_params=[param[str]("datastoreId", datastore_id), param[str]("imageSetId", image_set_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ImageFrameInformation | ImageFrameInformationDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetImageFrameResponse],
            error_mapper=get_image_frame_error_mapper,
            request_options=request_options,
        )

    async def get_image_set(
        self,
        datastore_id: str,
        image_set_id: str,
        *,
        version: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetImageSetResponse, GetImageSetErrorBody]:
        """Get image set properties.

        Args:
            datastore_id: The data store identifier.
            image_set_id: The image set identifier.
            version: The image set version identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/datastore/{datastoreId}/imageSet/{imageSetId}/getImageSet"),
            path_params=[param[str]("datastoreId", datastore_id), param[str]("imageSetId", image_set_id)],
            query_params=[param[str | None]("version", version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetImageSetResponse],
            error_mapper=get_image_set_error_mapper,
            request_options=request_options,
        )

    async def get_image_set_metadata(
        self,
        datastore_id: str,
        image_set_id: str,
        *,
        version: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetImageSetMetadataResponse, GetImageSetMetadataErrorBody]:
        """Get metadata attributes for an image set.

        Args:
            datastore_id: The data store identifier.
            image_set_id: The image set identifier.
            version: The image set version identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/datastore/{datastoreId}/imageSet/{imageSetId}/getImageSetMetadata"),
            path_params=[param[str]("datastoreId", datastore_id), param[str]("imageSetId", image_set_id)],
            query_params=[param[str | None]("version", version)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetImageSetMetadataResponse],
            error_mapper=get_image_set_metadata_error_mapper,
            request_options=request_options,
        )

    async def list_datastores(
        self,
        *,
        datastore_status: DatastoreStatusListDatastoresOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDatastoresResponse, ListDatastoresErrorBody]:
        """List data stores.

        Args:
            datastore_status: The data store status.
            next_token: The pagination token used to request the list of data stores on the next page.
            max_results: Valid Range: Minimum value of 1. Maximum value of 50.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/datastore"),
            query_params=[
                param[DatastoreStatusListDatastoresOrStr | None]("datastoreStatus", datastore_status),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDatastoresResponse],
            error_mapper=list_datastores_error_mapper,
            request_options=request_options,
        )

    async def list_image_set_versions(
        self,
        datastore_id: str,
        image_set_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListImageSetVersionsResponse, ListImageSetVersionsErrorBody]:
        """List image set versions.

        Args:
            datastore_id: The data store identifier.
            image_set_id: The image set identifier.
            next_token: The pagination token used to request the list of image set versions on the next page.
            max_results: The max results count.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/datastore/{datastoreId}/imageSet/{imageSetId}/listImageSetVersions"),
            path_params=[param[str]("datastoreId", datastore_id), param[str]("imageSetId", image_set_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListImageSetVersionsResponse],
            error_mapper=list_image_set_versions_error_mapper,
            request_options=request_options,
        )

    async def search_image_sets(
        self,
        datastore_id: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        body: SearchCriteria | SearchCriteriaDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SearchImageSetsResponse, SearchImageSetsErrorBody]:
        """Search image sets based on defined input attributes. SearchImageSets accepts a single search query parameter
        and returns a paginated response of all image sets that have the matching criteria. All date range queries must
        be input as (lowerBound, upperBound). By default, SearchImageSets uses the updatedAt field for sorting in
        descending order from newest to oldest.

        Args:
            datastore_id: The identifier of the data store where the image sets reside.
            max_results: The maximum number of results that can be returned in a search.
            next_token: The token used for pagination of results returned in the response. Use the token returned from
                the previous request to continue results where the previous request ended.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/datastore/{datastoreId}/searchImageSets"),
            path_params=[param[str]("datastoreId", datastore_id)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SearchCriteria | SearchCriteriaDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SearchImageSetsResponse],
            error_mapper=search_image_sets_error_mapper,
            request_options=request_options,
        )

    async def update_image_set_metadata(
        self,
        datastore_id: str,
        image_set_id: str,
        latest_version: str,
        *,
        force: bool | None = None,
        include_study_image_sets: bool | None = None,
        body: MetadataUpdates | MetadataUpdatesDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateImageSetMetadataResponse, UpdateImageSetMetadataErrorBody]:
        """Update image set metadata attributes.

        Args:
            datastore_id: The data store identifier.
            image_set_id: The image set identifier.
            latest_version: The latest image set version identifier.
            force: Setting this flag will force the UpdateImageSetMetadata operation for the following attributes:
                Tag.StudyInstanceUID, Tag.SeriesInstanceUID, Tag.SOPInstanceUID, and Tag.StudyID Adding, removing, or
                updating private tags for an individual SOP Instance
            include_study_image_sets: Flag to apply the metadata updates to all image sets in the same Study as the
                requested image set ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/datastore/{datastoreId}/imageSet/{imageSetId}/updateImageSetMetadata"),
            path_params=[param[str]("datastoreId", datastore_id), param[str]("imageSetId", image_set_id)],
            query_params=[
                param[str]("latestVersion", latest_version),
                param[bool | None]("force", force),
                param[bool | None]("includeStudyImageSets", include_study_image_sets),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[MetadataUpdates | MetadataUpdatesDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateImageSetMetadataResponse],
            error_mapper=update_image_set_metadata_error_mapper,
            request_options=request_options,
        )
