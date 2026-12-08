<!-- Generated file — do not edit; regenerated with the SDK. -->

# GetDicomImportJob — operations

Accessor: `client.get_dicom_import_job` · Source: `amazon_healthimaging/apis/get_dicom_import_job.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.get_dicom_import_job.get_dicom_import_job

- **Route**: `GET /getDICOMImportJob/datastore/{datastoreId}/job/{jobId}`
- **Auth**: `sigv4`
- **Signature**: `def get_dicom_import_job(datastore_id: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `datastore_id`, `job_id`
- **Params**: `datastore_id` — path `datastoreId` · `job_id` — path `jobId`
- **Returns (parsed)**: `GetDicomImportJobResponse`
- **Returns (raw)**: `ApiResult[GetDicomImportJobResponse, GetDicomImportJobErrorBody]`
- **Error**: `GetDicomImportJobErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDicomImportJobResponse` | `amazon_healthimaging/models/get_dicom_import_job_response.py` |
| `GetDicomImportJobErrorBody` | `amazon_healthimaging/errors/get_dicom_import_job_error.py` |
| `ValidationException` | `amazon_healthimaging/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthimaging/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthimaging/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_healthimaging/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthimaging/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthimaging/models/internal_server_exception.py` |

