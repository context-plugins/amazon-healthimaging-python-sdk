from __future__ import annotations

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.list_dicom_import_jobs_error import ListDicomImportJobsErrorBody, list_dicom_import_jobs_error_mapper
from ..models.enums.job_status_list_dicom_import_jobs import JobStatusListDicomImportJobsOrStr
from ..models.list_dicom_import_jobs_response import ListDicomImportJobsResponse
from ..server.server import Server


class ListDicomImportJobs:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ListDicomImportJobsWithRawResponse(client, server, auth)

    def list_dicom_import_jobs(
        self,
        datastore_id: str,
        *,
        job_status: JobStatusListDicomImportJobsOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDicomImportJobsResponse:
        """List import jobs created for a specific data store.

        Args:
            datastore_id: The data store identifier.
            job_status: The filters for listing import jobs based on status.
            next_token: The pagination token used to request the list of import jobs on the next page.
            max_results: The max results count. The upper bound is determined by load testing.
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
            self._with_raw_response.list_dicom_import_jobs(
                datastore_id,
                job_status=job_status,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> ListDicomImportJobsWithRawResponse:
        return self._with_raw_response


class AsyncListDicomImportJobs:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncListDicomImportJobsWithRawResponse(client, server, auth)

    async def list_dicom_import_jobs(
        self,
        datastore_id: str,
        *,
        job_status: JobStatusListDicomImportJobsOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDicomImportJobsResponse:
        """List import jobs created for a specific data store.

        Args:
            datastore_id: The data store identifier.
            job_status: The filters for listing import jobs based on status.
            next_token: The pagination token used to request the list of import jobs on the next page.
            max_results: The max results count. The upper bound is determined by load testing.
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
            await self._with_raw_response.list_dicom_import_jobs(
                datastore_id,
                job_status=job_status,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncListDicomImportJobsWithRawResponse:
        return self._with_raw_response


class ListDicomImportJobsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_dicom_import_jobs(
        self,
        datastore_id: str,
        *,
        job_status: JobStatusListDicomImportJobsOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDicomImportJobsResponse, ListDicomImportJobsErrorBody]:
        """List import jobs created for a specific data store.

        Args:
            datastore_id: The data store identifier.
            job_status: The filters for listing import jobs based on status.
            next_token: The pagination token used to request the list of import jobs on the next page.
            max_results: The max results count. The upper bound is determined by load testing.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/listDICOMImportJobs/datastore/{datastoreId}"),
            path_params=[param[str]("datastoreId", datastore_id)],
            query_params=[
                param[JobStatusListDicomImportJobsOrStr | None]("jobStatus", job_status),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDicomImportJobsResponse],
            error_mapper=list_dicom_import_jobs_error_mapper,
            request_options=request_options,
        )


class AsyncListDicomImportJobsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_dicom_import_jobs(
        self,
        datastore_id: str,
        *,
        job_status: JobStatusListDicomImportJobsOrStr | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDicomImportJobsResponse, ListDicomImportJobsErrorBody]:
        """List import jobs created for a specific data store.

        Args:
            datastore_id: The data store identifier.
            job_status: The filters for listing import jobs based on status.
            next_token: The pagination token used to request the list of import jobs on the next page.
            max_results: The max results count. The upper bound is determined by load testing.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/listDICOMImportJobs/datastore/{datastoreId}"),
            path_params=[param[str]("datastoreId", datastore_id)],
            query_params=[
                param[JobStatusListDicomImportJobsOrStr | None]("jobStatus", job_status),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDicomImportJobsResponse],
            error_mapper=list_dicom_import_jobs_error_mapper,
            request_options=request_options,
        )
