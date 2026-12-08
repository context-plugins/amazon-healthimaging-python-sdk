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
from ..errors.get_dicom_import_job_error import GetDicomImportJobErrorBody, get_dicom_import_job_error_mapper
from ..models.get_dicom_import_job_response import GetDicomImportJobResponse
from ..server.server import Server


class GetDicomImportJob:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GetDicomImportJobWithRawResponse(client, server, auth)

    def get_dicom_import_job(
        self, datastore_id: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetDicomImportJobResponse:
        """Get the import job properties to learn more about the job or job progress. The jobStatus refers to the
        execution of the import job. Therefore, an import job can return a jobStatus as COMPLETED even if validation
        issues are discovered during the import process. If a jobStatus returns as COMPLETED, we still recommend you
        review the output manifests written to S3, as they provide details on the success or failure of individual P10
        object imports.

        Args:
            datastore_id: The data store identifier.
            job_id: The import job identifier.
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
            self._with_raw_response.get_dicom_import_job(datastore_id, job_id, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> GetDicomImportJobWithRawResponse:
        return self._with_raw_response


class AsyncGetDicomImportJob:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGetDicomImportJobWithRawResponse(client, server, auth)

    async def get_dicom_import_job(
        self, datastore_id: str, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetDicomImportJobResponse:
        """Get the import job properties to learn more about the job or job progress. The jobStatus refers to the
        execution of the import job. Therefore, an import job can return a jobStatus as COMPLETED even if validation
        issues are discovered during the import process. If a jobStatus returns as COMPLETED, we still recommend you
        review the output manifests written to S3, as they provide details on the success or failure of individual P10
        object imports.

        Args:
            datastore_id: The data store identifier.
            job_id: The import job identifier.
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
            await self._with_raw_response.get_dicom_import_job(datastore_id, job_id, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncGetDicomImportJobWithRawResponse:
        return self._with_raw_response


class GetDicomImportJobWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_dicom_import_job(
        self, datastore_id: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetDicomImportJobResponse, GetDicomImportJobErrorBody]:
        """Get the import job properties to learn more about the job or job progress. The jobStatus refers to the
        execution of the import job. Therefore, an import job can return a jobStatus as COMPLETED even if validation
        issues are discovered during the import process. If a jobStatus returns as COMPLETED, we still recommend you
        review the output manifests written to S3, as they provide details on the success or failure of individual P10
        object imports.

        Args:
            datastore_id: The data store identifier.
            job_id: The import job identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/getDICOMImportJob/datastore/{datastoreId}/job/{jobId}"),
            path_params=[param[str]("datastoreId", datastore_id), param[str]("jobId", job_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDicomImportJobResponse],
            error_mapper=get_dicom_import_job_error_mapper,
            request_options=request_options,
        )


class AsyncGetDicomImportJobWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_dicom_import_job(
        self, datastore_id: str, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetDicomImportJobResponse, GetDicomImportJobErrorBody]:
        """Get the import job properties to learn more about the job or job progress. The jobStatus refers to the
        execution of the import job. Therefore, an import job can return a jobStatus as COMPLETED even if validation
        issues are discovered during the import process. If a jobStatus returns as COMPLETED, we still recommend you
        review the output manifests written to S3, as they provide details on the success or failure of individual P10
        object imports.

        Args:
            datastore_id: The data store identifier.
            job_id: The import job identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/getDICOMImportJob/datastore/{datastoreId}/job/{jobId}"),
            path_params=[param[str]("datastoreId", datastore_id), param[str]("jobId", job_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDicomImportJobResponse],
            error_mapper=get_dicom_import_job_error_mapper,
            request_options=request_options,
        )
