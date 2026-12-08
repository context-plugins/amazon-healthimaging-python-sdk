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
from ..errors.start_dicom_import_job_error import StartDicomImportJobErrorBody, start_dicom_import_job_error_mapper
from ..models.start_dicom_import_job_datastore_request import (
    StartDicomImportJobDatastoreRequest,
    StartDicomImportJobDatastoreRequestDict,
)
from ..models.start_dicom_import_job_response import StartDicomImportJobResponse
from ..server.server import Server


class StartDicomImportJob:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = StartDicomImportJobWithRawResponse(client, server, auth)

    def start_dicom_import_job(
        self,
        datastore_id: str,
        *,
        body: StartDicomImportJobDatastoreRequest | StartDicomImportJobDatastoreRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartDicomImportJobResponse:
        """Start importing bulk data into an ACTIVE data store. The import job imports DICOM P10 files or enhances
        existing DICOM files with JSON metadata. The importConfiguration parameter specifies the import type. The data
        is found in the S3 prefix specified by the inputS3Uri parameter. The import job stores processing results in the
        file specified by the outputS3Uri parameter.

        Args:
            datastore_id: The data store identifier.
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
            self._with_raw_response.start_dicom_import_job(datastore_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> StartDicomImportJobWithRawResponse:
        return self._with_raw_response


class AsyncStartDicomImportJob:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncStartDicomImportJobWithRawResponse(client, server, auth)

    async def start_dicom_import_job(
        self,
        datastore_id: str,
        *,
        body: StartDicomImportJobDatastoreRequest | StartDicomImportJobDatastoreRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartDicomImportJobResponse:
        """Start importing bulk data into an ACTIVE data store. The import job imports DICOM P10 files or enhances
        existing DICOM files with JSON metadata. The importConfiguration parameter specifies the import type. The data
        is found in the S3 prefix specified by the inputS3Uri parameter. The import job stores processing results in the
        file specified by the outputS3Uri parameter.

        Args:
            datastore_id: The data store identifier.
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
            await self._with_raw_response.start_dicom_import_job(
                datastore_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncStartDicomImportJobWithRawResponse:
        return self._with_raw_response


class StartDicomImportJobWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def start_dicom_import_job(
        self,
        datastore_id: str,
        *,
        body: StartDicomImportJobDatastoreRequest | StartDicomImportJobDatastoreRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartDicomImportJobResponse, StartDicomImportJobErrorBody]:
        """Start importing bulk data into an ACTIVE data store. The import job imports DICOM P10 files or enhances
        existing DICOM files with JSON metadata. The importConfiguration parameter specifies the import type. The data
        is found in the S3 prefix specified by the inputS3Uri parameter. The import job stores processing results in the
        file specified by the outputS3Uri parameter.

        Args:
            datastore_id: The data store identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/startDICOMImportJob/datastore/{datastoreId}"),
            path_params=[param[str]("datastoreId", datastore_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StartDicomImportJobDatastoreRequest | StartDicomImportJobDatastoreRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartDicomImportJobResponse],
            error_mapper=start_dicom_import_job_error_mapper,
            request_options=request_options,
        )


class AsyncStartDicomImportJobWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def start_dicom_import_job(
        self,
        datastore_id: str,
        *,
        body: StartDicomImportJobDatastoreRequest | StartDicomImportJobDatastoreRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartDicomImportJobResponse, StartDicomImportJobErrorBody]:
        """Start importing bulk data into an ACTIVE data store. The import job imports DICOM P10 files or enhances
        existing DICOM files with JSON metadata. The importConfiguration parameter specifies the import type. The data
        is found in the S3 prefix specified by the inputS3Uri parameter. The import job stores processing results in the
        file specified by the outputS3Uri parameter.

        Args:
            datastore_id: The data store identifier.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/startDICOMImportJob/datastore/{datastoreId}"),
            path_params=[param[str]("datastoreId", datastore_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StartDicomImportJobDatastoreRequest | StartDicomImportJobDatastoreRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartDicomImportJobResponse],
            error_mapper=start_dicom_import_job_error_mapper,
            request_options=request_options,
        )
