<!-- Generated file — do not edit; regenerated with the SDK. -->

# StartDicomImportJob — operations

Accessor: `client.start_dicom_import_job` · Source: `amazon_healthimaging/apis/start_dicom_import_job.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.start_dicom_import_job.start_dicom_import_job

- **Route**: `POST /startDICOMImportJob/datastore/{datastoreId}`
- **Auth**: `sigv4`
- **Signature**: `def start_dicom_import_job(datastore_id: str, *, body: StartDicomImportJobDatastoreRequest | StartDicomImportJobDatastoreRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `datastore_id`
- **Params**: `datastore_id` — path `datastoreId` · `body` — JSON body
- **Returns (parsed)**: `StartDicomImportJobResponse`
- **Returns (raw)**: `ApiResult[StartDicomImportJobResponse, StartDicomImportJobErrorBody]`
- **Error**: `StartDicomImportJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StartDicomImportJobDatastoreRequest` | `amazon_healthimaging/models/start_dicom_import_job_datastore_request.py` |
| `StartDicomImportJobDatastoreRequestDict` | `amazon_healthimaging/models/start_dicom_import_job_datastore_request.py` |
| `StartDicomImportJobResponse` | `amazon_healthimaging/models/start_dicom_import_job_response.py` |
| `StartDicomImportJobErrorBody` | `amazon_healthimaging/errors/start_dicom_import_job_error.py` |
| `ValidationException` | `amazon_healthimaging/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthimaging/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthimaging/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthimaging/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_healthimaging/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthimaging/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthimaging/models/internal_server_exception.py` |

