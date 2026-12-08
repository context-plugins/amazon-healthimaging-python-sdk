<!-- Generated file — do not edit; regenerated with the SDK. -->

# ListDicomImportJobs — operations

Accessor: `client.list_dicom_import_jobs` · Source: `amazon_healthimaging/apis/list_dicom_import_jobs.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.list_dicom_import_jobs.list_dicom_import_jobs

- **Route**: `GET /listDICOMImportJobs/datastore/{datastoreId}`
- **Auth**: `sigv4`
- **Signature**: `def list_dicom_import_jobs(datastore_id: str, *, job_status: JobStatusListDicomImportJobsOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `datastore_id`
- **Params**: `datastore_id` — path `datastoreId` · `job_status` — query `jobStatus` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListDicomImportJobsResponse`
- **Returns (raw)**: `ApiResult[ListDicomImportJobsResponse, ListDicomImportJobsErrorBody]`
- **Error**: `ListDicomImportJobsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `JobStatusListDicomImportJobsOrStr` | `amazon_healthimaging/models/enums/job_status_list_dicom_import_jobs.py` |
| `ListDicomImportJobsResponse` | `amazon_healthimaging/models/list_dicom_import_jobs_response.py` |
| `ListDicomImportJobsErrorBody` | `amazon_healthimaging/errors/list_dicom_import_jobs_error.py` |
| `ValidationException` | `amazon_healthimaging/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthimaging/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthimaging/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_healthimaging/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthimaging/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthimaging/models/internal_server_exception.py` |

