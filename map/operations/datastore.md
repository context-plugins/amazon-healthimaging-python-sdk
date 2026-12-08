<!-- Generated file — do not edit; regenerated with the SDK. -->

# Datastore — operations

Accessor: `client.datastore` · Source: `amazon_healthimaging/apis/datastore.py` · 12 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.datastore.copy_image_set

- **Route**: `POST /datastore/{datastoreId}/imageSet/{sourceImageSetId}/copyImageSet`
- **Auth**: `sigv4`
- **Signature**: `def copy_image_set(datastore_id: str, source_image_set_id: str, *, force: bool | None = None, promote_to_primary: bool | None = None, body: CopyImageSetInformation | CopyImageSetInformationDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `datastore_id`, `source_image_set_id`
- **Params**: `datastore_id` — path `datastoreId` · `source_image_set_id` — path `sourceImageSetId` · `force` — query · `promote_to_primary` — query `promoteToPrimary` · `body` — JSON body
- **Returns (parsed)**: `CopyImageSetResponse`
- **Returns (raw)**: `ApiResult[CopyImageSetResponse, CopyImageSetErrorBody]`
- **Error**: `CopyImageSetErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CopyImageSetInformation` | `amazon_healthimaging/models/copy_image_set_information.py` |
| `CopyImageSetInformationDict` | `amazon_healthimaging/models/copy_image_set_information.py` |
| `CopyImageSetResponse` | `amazon_healthimaging/models/copy_image_set_response.py` |
| `CopyImageSetErrorBody` | `amazon_healthimaging/errors/copy_image_set_error.py` |
| `ValidationException` | `amazon_healthimaging/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthimaging/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthimaging/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthimaging/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_healthimaging/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthimaging/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthimaging/models/internal_server_exception.py` |

### client.datastore.create_datastore

- **Route**: `POST /datastore`
- **Auth**: `sigv4`
- **Signature**: `def create_datastore(*, body: DatastoreRequest | DatastoreRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateDatastoreResponse`
- **Returns (raw)**: `ApiResult[CreateDatastoreResponse, CreateDatastoreErrorBody]`
- **Error**: `CreateDatastoreErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DatastoreRequest` | `amazon_healthimaging/models/datastore_request.py` |
| `DatastoreRequestDict` | `amazon_healthimaging/models/datastore_request.py` |
| `CreateDatastoreResponse` | `amazon_healthimaging/models/create_datastore_response.py` |
| `CreateDatastoreErrorBody` | `amazon_healthimaging/errors/create_datastore_error.py` |
| `ValidationException` | `amazon_healthimaging/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthimaging/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthimaging/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthimaging/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_healthimaging/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthimaging/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthimaging/models/internal_server_exception.py` |

### client.datastore.delete_datastore

- **Route**: `DELETE /datastore/{datastoreId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_datastore(datastore_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `datastore_id`
- **Params**: `datastore_id` — path `datastoreId`
- **Returns (parsed)**: `DeleteDatastoreResponse`
- **Returns (raw)**: `ApiResult[DeleteDatastoreResponse, DeleteDatastoreErrorBody]`
- **Error**: `DeleteDatastoreErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDatastoreResponse` | `amazon_healthimaging/models/delete_datastore_response.py` |
| `DeleteDatastoreErrorBody` | `amazon_healthimaging/errors/delete_datastore_error.py` |
| `ValidationException` | `amazon_healthimaging/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthimaging/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthimaging/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_healthimaging/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthimaging/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthimaging/models/internal_server_exception.py` |

### client.datastore.delete_image_set

- **Route**: `POST /datastore/{datastoreId}/imageSet/{imageSetId}/deleteImageSet`
- **Auth**: `sigv4`
- **Signature**: `def delete_image_set(datastore_id: str, image_set_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `datastore_id`, `image_set_id`
- **Params**: `datastore_id` — path `datastoreId` · `image_set_id` — path `imageSetId`
- **Returns (parsed)**: `DeleteImageSetResponse`
- **Returns (raw)**: `ApiResult[DeleteImageSetResponse, DeleteImageSetErrorBody]`
- **Error**: `DeleteImageSetErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteImageSetResponse` | `amazon_healthimaging/models/delete_image_set_response.py` |
| `DeleteImageSetErrorBody` | `amazon_healthimaging/errors/delete_image_set_error.py` |
| `ValidationException` | `amazon_healthimaging/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthimaging/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthimaging/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_healthimaging/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthimaging/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthimaging/models/internal_server_exception.py` |

### client.datastore.get_datastore

- **Route**: `GET /datastore/{datastoreId}`
- **Auth**: `sigv4`
- **Signature**: `def get_datastore(datastore_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `datastore_id`
- **Params**: `datastore_id` — path `datastoreId`
- **Returns (parsed)**: `GetDatastoreResponse`
- **Returns (raw)**: `ApiResult[GetDatastoreResponse, GetDatastoreErrorBody]`
- **Error**: `GetDatastoreErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDatastoreResponse` | `amazon_healthimaging/models/get_datastore_response.py` |
| `GetDatastoreErrorBody` | `amazon_healthimaging/errors/get_datastore_error.py` |
| `ValidationException` | `amazon_healthimaging/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthimaging/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthimaging/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_healthimaging/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthimaging/models/internal_server_exception.py` |

### client.datastore.get_image_frame

- **Route**: `POST /datastore/{datastoreId}/imageSet/{imageSetId}/getImageFrame`
- **Auth**: `sigv4`
- **Signature**: `def get_image_frame(datastore_id: str, image_set_id: str, *, body: ImageFrameInformation | ImageFrameInformationDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `datastore_id`, `image_set_id`
- **Params**: `datastore_id` — path `datastoreId` · `image_set_id` — path `imageSetId` · `body` — JSON body
- **Returns (parsed)**: `GetImageFrameResponse`
- **Returns (raw)**: `ApiResult[GetImageFrameResponse, GetImageFrameErrorBody]`
- **Error**: `GetImageFrameErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `NotAcceptableException` [406] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ImageFrameInformation` | `amazon_healthimaging/models/image_frame_information.py` |
| `ImageFrameInformationDict` | `amazon_healthimaging/models/image_frame_information.py` |
| `GetImageFrameResponse` | `amazon_healthimaging/models/get_image_frame_response.py` |
| `GetImageFrameErrorBody` | `amazon_healthimaging/errors/get_image_frame_error.py` |
| `BadRequestException` | `amazon_healthimaging/models/bad_request_exception.py` |
| `AccessDeniedException` | `amazon_healthimaging/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthimaging/models/resource_not_found_exception.py` |
| `NotAcceptableException` | `amazon_healthimaging/models/not_acceptable_exception.py` |
| `ConflictException` | `amazon_healthimaging/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthimaging/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthimaging/models/internal_server_exception.py` |

### client.datastore.get_image_set

- **Route**: `POST /datastore/{datastoreId}/imageSet/{imageSetId}/getImageSet`
- **Auth**: `sigv4`
- **Signature**: `def get_image_set(datastore_id: str, image_set_id: str, *, version: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `datastore_id`, `image_set_id`
- **Params**: `datastore_id` — path `datastoreId` · `image_set_id` — path `imageSetId` · `version` — query
- **Returns (parsed)**: `GetImageSetResponse`
- **Returns (raw)**: `ApiResult[GetImageSetResponse, GetImageSetErrorBody]`
- **Error**: `GetImageSetErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetImageSetResponse` | `amazon_healthimaging/models/get_image_set_response.py` |
| `GetImageSetErrorBody` | `amazon_healthimaging/errors/get_image_set_error.py` |
| `ValidationException` | `amazon_healthimaging/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthimaging/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthimaging/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_healthimaging/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthimaging/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthimaging/models/internal_server_exception.py` |

### client.datastore.get_image_set_metadata

- **Route**: `POST /datastore/{datastoreId}/imageSet/{imageSetId}/getImageSetMetadata`
- **Auth**: `sigv4`
- **Signature**: `def get_image_set_metadata(datastore_id: str, image_set_id: str, *, version: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `datastore_id`, `image_set_id`
- **Params**: `datastore_id` — path `datastoreId` · `image_set_id` — path `imageSetId` · `version` — query
- **Returns (parsed)**: `GetImageSetMetadataResponse`
- **Returns (raw)**: `ApiResult[GetImageSetMetadataResponse, GetImageSetMetadataErrorBody]`
- **Error**: `GetImageSetMetadataErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetImageSetMetadataResponse` | `amazon_healthimaging/models/get_image_set_metadata_response.py` |
| `GetImageSetMetadataErrorBody` | `amazon_healthimaging/errors/get_image_set_metadata_error.py` |
| `ValidationException` | `amazon_healthimaging/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthimaging/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthimaging/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_healthimaging/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthimaging/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthimaging/models/internal_server_exception.py` |

### client.datastore.list_datastores

- **Route**: `GET /datastore`
- **Auth**: `sigv4`
- **Signature**: `def list_datastores(*, datastore_status: DatastoreStatusListDatastoresOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `datastore_status` — query `datastoreStatus` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListDatastoresResponse`
- **Returns (raw)**: `ApiResult[ListDatastoresResponse, ListDatastoresErrorBody]`
- **Error**: `ListDatastoresErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DatastoreStatusListDatastoresOrStr` | `amazon_healthimaging/models/enums/datastore_status_list_datastores.py` |
| `ListDatastoresResponse` | `amazon_healthimaging/models/list_datastores_response.py` |
| `ListDatastoresErrorBody` | `amazon_healthimaging/errors/list_datastores_error.py` |
| `ValidationException` | `amazon_healthimaging/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthimaging/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_healthimaging/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthimaging/models/internal_server_exception.py` |

### client.datastore.list_image_set_versions

- **Route**: `POST /datastore/{datastoreId}/imageSet/{imageSetId}/listImageSetVersions`
- **Auth**: `sigv4`
- **Signature**: `def list_image_set_versions(datastore_id: str, image_set_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `datastore_id`, `image_set_id`
- **Params**: `datastore_id` — path `datastoreId` · `image_set_id` — path `imageSetId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListImageSetVersionsResponse`
- **Returns (raw)**: `ApiResult[ListImageSetVersionsResponse, ListImageSetVersionsErrorBody]`
- **Error**: `ListImageSetVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListImageSetVersionsResponse` | `amazon_healthimaging/models/list_image_set_versions_response.py` |
| `ListImageSetVersionsErrorBody` | `amazon_healthimaging/errors/list_image_set_versions_error.py` |
| `ValidationException` | `amazon_healthimaging/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthimaging/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthimaging/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_healthimaging/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthimaging/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthimaging/models/internal_server_exception.py` |

### client.datastore.search_image_sets

- **Route**: `POST /datastore/{datastoreId}/searchImageSets`
- **Auth**: `sigv4`
- **Signature**: `def search_image_sets(datastore_id: str, *, max_results: int | None = None, next_token: str | None = None, body: SearchCriteria | SearchCriteriaDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `datastore_id`
- **Params**: `datastore_id` — path `datastoreId` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `body` — JSON body
- **Returns (parsed)**: `SearchImageSetsResponse`
- **Returns (raw)**: `ApiResult[SearchImageSetsResponse, SearchImageSetsErrorBody]`
- **Error**: `SearchImageSetsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SearchCriteria` | `amazon_healthimaging/models/search_criteria.py` |
| `SearchCriteriaDict` | `amazon_healthimaging/models/search_criteria.py` |
| `SearchImageSetsResponse` | `amazon_healthimaging/models/search_image_sets_response.py` |
| `SearchImageSetsErrorBody` | `amazon_healthimaging/errors/search_image_sets_error.py` |
| `ValidationException` | `amazon_healthimaging/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_healthimaging/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthimaging/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_healthimaging/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthimaging/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthimaging/models/internal_server_exception.py` |

### client.datastore.update_image_set_metadata

- **Route**: `POST /datastore/{datastoreId}/imageSet/{imageSetId}/updateImageSetMetadata`
- **Auth**: `sigv4`
- **Signature**: `def update_image_set_metadata(datastore_id: str, image_set_id: str, latest_version: str, *, force: bool | None = None, include_study_image_sets: bool | None = None, body: MetadataUpdates | MetadataUpdatesDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `datastore_id`, `image_set_id`, `latest_version`
- **Params**: `datastore_id` — path `datastoreId` · `image_set_id` — path `imageSetId` · `latest_version` — query `latestVersion` · `force` — query · `include_study_image_sets` — query `includeStudyImageSets` · `body` — JSON body
- **Returns (parsed)**: `UpdateImageSetMetadataResponse`
- **Returns (raw)**: `ApiResult[UpdateImageSetMetadataResponse, UpdateImageSetMetadataErrorBody]`
- **Error**: `UpdateImageSetMetadataErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `MetadataUpdates` | `amazon_healthimaging/models/metadata_updates.py` |
| `MetadataUpdatesDict` | `amazon_healthimaging/models/metadata_updates.py` |
| `UpdateImageSetMetadataResponse` | `amazon_healthimaging/models/update_image_set_metadata_response.py` |
| `UpdateImageSetMetadataErrorBody` | `amazon_healthimaging/errors/update_image_set_metadata_error.py` |
| `ValidationException` | `amazon_healthimaging/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_healthimaging/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_healthimaging/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_healthimaging/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_healthimaging/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_healthimaging/models/throttling_exception.py` |
| `InternalServerException` | `amazon_healthimaging/models/internal_server_exception.py` |

