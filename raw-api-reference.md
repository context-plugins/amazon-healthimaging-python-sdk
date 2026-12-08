# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonHealthimagingClient](amazon_healthimaging/client.py)

## Datastore

> Source: [Datastore](amazon_healthimaging/apis/datastore.py)

<details>
<summary><code>def copy_image_set(datastore_id: str, source_image_set_id: str, *, force: bool | None = None, promote_to_primary: bool | None = None, body: CopyImageSetInformation | CopyImageSetInformationDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CopyImageSetResponse, CopyImageSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Copy an image set.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.datastore.with_raw_response.copy_image_set("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CopyImageSetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CopyImageSetErrorBody
```

**Async**

```python
result = await async_client.datastore.with_raw_response.copy_image_set("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CopyImageSetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CopyImageSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>datastore_id</code> | <code>str</code> | The data store identifier. |
| <code>source_image_set_id</code> | <code>str</code> | The source image set identifier. |
| <code>force</code> | <code>bool \| None</code> | Providing this parameter will force completion of the CopyImageSet operation, even if there are inconsistent Patient, Study, and/or Series level metadata elements between the sourceImageSet and destinationImageSet.<br>**Default**: <code>None</code> |
| <code>promote_to_primary</code> | <code>bool \| None</code> | Providing this parameter will configure the CopyImageSet operation to promote the given image set to the primary DICOM hierarchy. If successful, a new primary image set ID will be returned as the destination image set.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[CopyImageSetInformation](amazon_healthimaging/models/copy_image_set_information.py) \| [CopyImageSetInformationDict](amazon_healthimaging/models/copy_image_set_information.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthimaging/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthimaging/core/results.py)&#91;[CopyImageSetResponse](amazon_healthimaging/models/copy_image_set_response.py), [CopyImageSetErrorBody](amazon_healthimaging/errors/copy_image_set_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CopyImageSetResponse](amazon_healthimaging/models/copy_image_set_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CopyImageSetErrorBody](amazon_healthimaging/errors/copy_image_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthimaging/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthimaging/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthimaging/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthimaging/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthimaging/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthimaging/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthimaging/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthimaging/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_datastore(*, body: DatastoreRequest | DatastoreRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateDatastoreResponse, CreateDatastoreErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a data store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.datastore.with_raw_response.create_datastore()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDatastoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDatastoreErrorBody
```

**Async**

```python
result = await async_client.datastore.with_raw_response.create_datastore()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDatastoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDatastoreErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DatastoreRequest](amazon_healthimaging/models/datastore_request.py) \| [DatastoreRequestDict](amazon_healthimaging/models/datastore_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthimaging/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthimaging/core/results.py)&#91;[CreateDatastoreResponse](amazon_healthimaging/models/create_datastore_response.py), [CreateDatastoreErrorBody](amazon_healthimaging/errors/create_datastore_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateDatastoreResponse](amazon_healthimaging/models/create_datastore_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateDatastoreErrorBody](amazon_healthimaging/errors/create_datastore_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthimaging/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthimaging/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthimaging/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthimaging/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthimaging/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthimaging/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthimaging/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthimaging/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_datastore(datastore_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteDatastoreResponse, DeleteDatastoreErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete a data store. Before a data store can be deleted, you must first delete all image sets within it.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.datastore.with_raw_response.delete_datastore("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteDatastoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDatastoreErrorBody
```

**Async**

```python
result = await async_client.datastore.with_raw_response.delete_datastore("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteDatastoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDatastoreErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>datastore_id</code> | <code>str</code> | The data store identifier. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthimaging/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthimaging/core/results.py)&#91;[DeleteDatastoreResponse](amazon_healthimaging/models/delete_datastore_response.py), [DeleteDatastoreErrorBody](amazon_healthimaging/errors/delete_datastore_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteDatastoreResponse](amazon_healthimaging/models/delete_datastore_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteDatastoreErrorBody](amazon_healthimaging/errors/delete_datastore_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthimaging/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthimaging/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthimaging/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthimaging/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthimaging/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthimaging/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthimaging/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_image_set(datastore_id: str, image_set_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteImageSetResponse, DeleteImageSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete an image set.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.datastore.with_raw_response.delete_image_set("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteImageSetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteImageSetErrorBody
```

**Async**

```python
result = await async_client.datastore.with_raw_response.delete_image_set("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteImageSetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteImageSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>datastore_id</code> | <code>str</code> | The data store identifier. |
| <code>image_set_id</code> | <code>str</code> | The image set identifier. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthimaging/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthimaging/core/results.py)&#91;[DeleteImageSetResponse](amazon_healthimaging/models/delete_image_set_response.py), [DeleteImageSetErrorBody](amazon_healthimaging/errors/delete_image_set_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteImageSetResponse](amazon_healthimaging/models/delete_image_set_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteImageSetErrorBody](amazon_healthimaging/errors/delete_image_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthimaging/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthimaging/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthimaging/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthimaging/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthimaging/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthimaging/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthimaging/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_datastore(datastore_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetDatastoreResponse, GetDatastoreErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get data store properties.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.datastore.with_raw_response.get_datastore("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDatastoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDatastoreErrorBody
```

**Async**

```python
result = await async_client.datastore.with_raw_response.get_datastore("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDatastoreResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDatastoreErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>datastore_id</code> | <code>str</code> | The data store identifier. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthimaging/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthimaging/core/results.py)&#91;[GetDatastoreResponse](amazon_healthimaging/models/get_datastore_response.py), [GetDatastoreErrorBody](amazon_healthimaging/errors/get_datastore_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetDatastoreResponse](amazon_healthimaging/models/get_datastore_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDatastoreErrorBody](amazon_healthimaging/errors/get_datastore_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthimaging/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthimaging/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthimaging/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthimaging/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthimaging/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthimaging/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_image_frame(datastore_id: str, image_set_id: str, *, body: ImageFrameInformation | ImageFrameInformationDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetImageFrameResponse, GetImageFrameErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get an image frame (pixel data) for an image set.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.datastore.with_raw_response.get_image_frame("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetImageFrameResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetImageFrameErrorBody
```

**Async**

```python
result = await async_client.datastore.with_raw_response.get_image_frame("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetImageFrameResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetImageFrameErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>datastore_id</code> | <code>str</code> | The data store identifier. |
| <code>image_set_id</code> | <code>str</code> | The image set identifier. |
| <code>body</code> | <code>[ImageFrameInformation](amazon_healthimaging/models/image_frame_information.py) \| [ImageFrameInformationDict](amazon_healthimaging/models/image_frame_information.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthimaging/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthimaging/core/results.py)&#91;[GetImageFrameResponse](amazon_healthimaging/models/get_image_frame_response.py), [GetImageFrameErrorBody](amazon_healthimaging/errors/get_image_frame_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetImageFrameResponse](amazon_healthimaging/models/get_image_frame_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetImageFrameErrorBody](amazon_healthimaging/errors/get_image_frame_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_healthimaging/models/bad_request_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthimaging/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthimaging/models/resource_not_found_exception.py)</code> |
| 406 | <code>[NotAcceptableException](amazon_healthimaging/models/not_acceptable_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthimaging/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthimaging/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthimaging/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthimaging/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_image_set(datastore_id: str, image_set_id: str, *, version: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetImageSetResponse, GetImageSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get image set properties.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.datastore.with_raw_response.get_image_set("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetImageSetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetImageSetErrorBody
```

**Async**

```python
result = await async_client.datastore.with_raw_response.get_image_set("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetImageSetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetImageSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>datastore_id</code> | <code>str</code> | The data store identifier. |
| <code>image_set_id</code> | <code>str</code> | The image set identifier. |
| <code>version</code> | <code>str \| None</code> | The image set version identifier.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthimaging/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthimaging/core/results.py)&#91;[GetImageSetResponse](amazon_healthimaging/models/get_image_set_response.py), [GetImageSetErrorBody](amazon_healthimaging/errors/get_image_set_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetImageSetResponse](amazon_healthimaging/models/get_image_set_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetImageSetErrorBody](amazon_healthimaging/errors/get_image_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthimaging/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthimaging/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthimaging/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthimaging/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthimaging/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthimaging/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthimaging/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_image_set_metadata(datastore_id: str, image_set_id: str, *, version: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetImageSetMetadataResponse, GetImageSetMetadataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get metadata attributes for an image set.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.datastore.with_raw_response.get_image_set_metadata("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetImageSetMetadataResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetImageSetMetadataErrorBody
```

**Async**

```python
result = await async_client.datastore.with_raw_response.get_image_set_metadata(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetImageSetMetadataResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetImageSetMetadataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>datastore_id</code> | <code>str</code> | The data store identifier. |
| <code>image_set_id</code> | <code>str</code> | The image set identifier. |
| <code>version</code> | <code>str \| None</code> | The image set version identifier.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthimaging/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthimaging/core/results.py)&#91;[GetImageSetMetadataResponse](amazon_healthimaging/models/get_image_set_metadata_response.py), [GetImageSetMetadataErrorBody](amazon_healthimaging/errors/get_image_set_metadata_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetImageSetMetadataResponse](amazon_healthimaging/models/get_image_set_metadata_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetImageSetMetadataErrorBody](amazon_healthimaging/errors/get_image_set_metadata_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthimaging/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthimaging/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthimaging/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthimaging/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthimaging/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthimaging/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthimaging/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_datastores(*, datastore_status: DatastoreStatusListDatastoresOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDatastoresResponse, ListDatastoresErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List data stores.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.datastore.with_raw_response.list_datastores()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDatastoresResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDatastoresErrorBody
```

**Async**

```python
result = await async_client.datastore.with_raw_response.list_datastores()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDatastoresResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDatastoresErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>datastore_status</code> | <code>[DatastoreStatusListDatastoresOrStr](amazon_healthimaging/models/enums/datastore_status_list_datastores.py) \| None</code> | The data store status.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The pagination token used to request the list of data stores on the next page.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | Valid Range: Minimum value of 1. Maximum value of 50.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthimaging/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthimaging/core/results.py)&#91;[ListDatastoresResponse](amazon_healthimaging/models/list_datastores_response.py), [ListDatastoresErrorBody](amazon_healthimaging/errors/list_datastores_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDatastoresResponse](amazon_healthimaging/models/list_datastores_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDatastoresErrorBody](amazon_healthimaging/errors/list_datastores_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthimaging/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthimaging/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthimaging/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthimaging/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthimaging/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_image_set_versions(datastore_id: str, image_set_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListImageSetVersionsResponse, ListImageSetVersionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List image set versions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.datastore.with_raw_response.list_image_set_versions("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListImageSetVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListImageSetVersionsErrorBody
```

**Async**

```python
result = await async_client.datastore.with_raw_response.list_image_set_versions(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListImageSetVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListImageSetVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>datastore_id</code> | <code>str</code> | The data store identifier. |
| <code>image_set_id</code> | <code>str</code> | The image set identifier. |
| <code>next_token</code> | <code>str \| None</code> | The pagination token used to request the list of image set versions on the next page.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The max results count.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthimaging/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthimaging/core/results.py)&#91;[ListImageSetVersionsResponse](amazon_healthimaging/models/list_image_set_versions_response.py), [ListImageSetVersionsErrorBody](amazon_healthimaging/errors/list_image_set_versions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListImageSetVersionsResponse](amazon_healthimaging/models/list_image_set_versions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListImageSetVersionsErrorBody](amazon_healthimaging/errors/list_image_set_versions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthimaging/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthimaging/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthimaging/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthimaging/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthimaging/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthimaging/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthimaging/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_image_sets(datastore_id: str, *, max_results: int | None = None, next_token: str | None = None, body: SearchCriteria | SearchCriteriaDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SearchImageSetsResponse, SearchImageSetsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Search image sets based on defined input attributes. SearchImageSets accepts a single search query parameter and returns a paginated response of all image sets that have the matching criteria. All date range queries must be input as (lowerBound, upperBound). By default, SearchImageSets uses the updatedAt field for sorting in descending order from newest to oldest.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.datastore.with_raw_response.search_image_sets("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SearchImageSetsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchImageSetsErrorBody
```

**Async**

```python
result = await async_client.datastore.with_raw_response.search_image_sets("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SearchImageSetsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchImageSetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>datastore_id</code> | <code>str</code> | The identifier of the data store where the image sets reside. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results that can be returned in a search.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token used for pagination of results returned in the response. Use the token returned from the previous request to continue results where the previous request ended.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[SearchCriteria](amazon_healthimaging/models/search_criteria.py) \| [SearchCriteriaDict](amazon_healthimaging/models/search_criteria.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthimaging/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthimaging/core/results.py)&#91;[SearchImageSetsResponse](amazon_healthimaging/models/search_image_sets_response.py), [SearchImageSetsErrorBody](amazon_healthimaging/errors/search_image_sets_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SearchImageSetsResponse](amazon_healthimaging/models/search_image_sets_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[SearchImageSetsErrorBody](amazon_healthimaging/errors/search_image_sets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthimaging/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthimaging/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthimaging/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthimaging/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthimaging/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthimaging/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthimaging/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_image_set_metadata(datastore_id: str, image_set_id: str, latest_version: str, *, force: bool | None = None, include_study_image_sets: bool | None = None, body: MetadataUpdates | MetadataUpdatesDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateImageSetMetadataResponse, UpdateImageSetMetadataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update image set metadata attributes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.datastore.with_raw_response.update_image_set_metadata(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateImageSetMetadataResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateImageSetMetadataErrorBody
```

**Async**

```python
result = await async_client.datastore.with_raw_response.update_image_set_metadata(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateImageSetMetadataResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateImageSetMetadataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>datastore_id</code> | <code>str</code> | The data store identifier. |
| <code>image_set_id</code> | <code>str</code> | The image set identifier. |
| <code>latest_version</code> | <code>str</code> | The latest image set version identifier. |
| <code>force</code> | <code>bool \| None</code> | Setting this flag will force the UpdateImageSetMetadata operation for the following attributes: Tag.StudyInstanceUID, Tag.SeriesInstanceUID, Tag.SOPInstanceUID, and Tag.StudyID Adding, removing, or updating private tags for an individual SOP Instance<br>**Default**: <code>None</code> |
| <code>include_study_image_sets</code> | <code>bool \| None</code> | Flag to apply the metadata updates to all image sets in the same Study as the requested image set ID.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[MetadataUpdates](amazon_healthimaging/models/metadata_updates.py) \| [MetadataUpdatesDict](amazon_healthimaging/models/metadata_updates.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthimaging/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthimaging/core/results.py)&#91;[UpdateImageSetMetadataResponse](amazon_healthimaging/models/update_image_set_metadata_response.py), [UpdateImageSetMetadataErrorBody](amazon_healthimaging/errors/update_image_set_metadata_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateImageSetMetadataResponse](amazon_healthimaging/models/update_image_set_metadata_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateImageSetMetadataErrorBody](amazon_healthimaging/errors/update_image_set_metadata_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthimaging/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthimaging/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthimaging/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthimaging/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthimaging/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthimaging/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthimaging/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthimaging/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## GetDicomImportJob

> Source: [GetDicomImportJob](amazon_healthimaging/apis/get_dicom_import_job.py)

<details>
<summary><code>def get_dicom_import_job(datastore_id: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetDicomImportJobResponse, GetDicomImportJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the import job properties to learn more about the job or job progress. The jobStatus refers to the execution of the import job. Therefore, an import job can return a jobStatus as COMPLETED even if validation issues are discovered during the import process. If a jobStatus returns as COMPLETED, we still recommend you review the output manifests written to S3, as they provide details on the success or failure of individual P10 object imports.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.get_dicom_import_job.with_raw_response.get_dicom_import_job(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDicomImportJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDicomImportJobErrorBody
```

**Async**

```python
result = await async_client.get_dicom_import_job.with_raw_response.get_dicom_import_job(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDicomImportJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDicomImportJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>datastore_id</code> | <code>str</code> | The data store identifier. |
| <code>job_id</code> | <code>str</code> | The import job identifier. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthimaging/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthimaging/core/results.py)&#91;[GetDicomImportJobResponse](amazon_healthimaging/models/get_dicom_import_job_response.py), [GetDicomImportJobErrorBody](amazon_healthimaging/errors/get_dicom_import_job_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetDicomImportJobResponse](amazon_healthimaging/models/get_dicom_import_job_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDicomImportJobErrorBody](amazon_healthimaging/errors/get_dicom_import_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthimaging/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthimaging/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthimaging/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthimaging/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthimaging/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthimaging/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthimaging/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ListDicomImportJobs

> Source: [ListDicomImportJobs](amazon_healthimaging/apis/list_dicom_import_jobs.py)

<details>
<summary><code>def list_dicom_import_jobs(datastore_id: str, *, job_status: JobStatusListDicomImportJobsOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDicomImportJobsResponse, ListDicomImportJobsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List import jobs created for a specific data store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.list_dicom_import_jobs.with_raw_response.list_dicom_import_jobs("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDicomImportJobsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDicomImportJobsErrorBody
```

**Async**

```python
result = await async_client.list_dicom_import_jobs.with_raw_response.list_dicom_import_jobs("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDicomImportJobsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDicomImportJobsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>datastore_id</code> | <code>str</code> | The data store identifier. |
| <code>job_status</code> | <code>[JobStatusListDicomImportJobsOrStr](amazon_healthimaging/models/enums/job_status_list_dicom_import_jobs.py) \| None</code> | The filters for listing import jobs based on status.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The pagination token used to request the list of import jobs on the next page.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The max results count. The upper bound is determined by load testing.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthimaging/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthimaging/core/results.py)&#91;[ListDicomImportJobsResponse](amazon_healthimaging/models/list_dicom_import_jobs_response.py), [ListDicomImportJobsErrorBody](amazon_healthimaging/errors/list_dicom_import_jobs_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDicomImportJobsResponse](amazon_healthimaging/models/list_dicom_import_jobs_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDicomImportJobsErrorBody](amazon_healthimaging/errors/list_dicom_import_jobs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthimaging/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthimaging/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthimaging/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthimaging/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthimaging/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthimaging/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthimaging/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## StartDicomImportJob

> Source: [StartDicomImportJob](amazon_healthimaging/apis/start_dicom_import_job.py)

<details>
<summary><code>def start_dicom_import_job(datastore_id: str, *, body: StartDicomImportJobDatastoreRequest | StartDicomImportJobDatastoreRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartDicomImportJobResponse, StartDicomImportJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Start importing bulk data into an ACTIVE data store. The import job imports DICOM P10 files or enhances existing DICOM files with JSON metadata. The importConfiguration parameter specifies the import type. The data is found in the S3 prefix specified by the inputS3Uri parameter. The import job stores processing results in the file specified by the outputS3Uri parameter.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.start_dicom_import_job.with_raw_response.start_dicom_import_job("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartDicomImportJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartDicomImportJobErrorBody
```

**Async**

```python
result = await async_client.start_dicom_import_job.with_raw_response.start_dicom_import_job("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartDicomImportJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartDicomImportJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>datastore_id</code> | <code>str</code> | The data store identifier. |
| <code>body</code> | <code>[StartDicomImportJobDatastoreRequest](amazon_healthimaging/models/start_dicom_import_job_datastore_request.py) \| [StartDicomImportJobDatastoreRequestDict](amazon_healthimaging/models/start_dicom_import_job_datastore_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthimaging/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthimaging/core/results.py)&#91;[StartDicomImportJobResponse](amazon_healthimaging/models/start_dicom_import_job_response.py), [StartDicomImportJobErrorBody](amazon_healthimaging/errors/start_dicom_import_job_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartDicomImportJobResponse](amazon_healthimaging/models/start_dicom_import_job_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartDicomImportJobErrorBody](amazon_healthimaging/errors/start_dicom_import_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthimaging/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_healthimaging/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthimaging/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthimaging/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_healthimaging/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthimaging/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthimaging/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthimaging/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](amazon_healthimaging/apis/tags.py)

<details>
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all tags associated with a medical imaging resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the medical imaging resource to list tags for. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthimaging/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthimaging/core/results.py)&#91;[ListTagsForResourceResponse](amazon_healthimaging/models/list_tags_for_resource_response.py), [ListTagsForResourceErrorBody](amazon_healthimaging/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTagsForResourceResponse](amazon_healthimaging/models/list_tags_for_resource_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_healthimaging/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthimaging/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthimaging/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthimaging/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthimaging/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthimaging/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthimaging/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds a user-specifed key and value tag to a medical imaging resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the medical imaging resource that tags are being added to. |
| <code>body</code> | <code>[TagsRequest](amazon_healthimaging/models/tags_request.py) \| [TagsRequestDict](amazon_healthimaging/models/tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthimaging/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthimaging/core/results.py)&#91;dict&#91;str, Any&#93;, [TagResourceErrorBody](amazon_healthimaging/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_healthimaging/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthimaging/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthimaging/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthimaging/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthimaging/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthimaging/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthimaging/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes tags from a medical imaging resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the medical imaging resource that tags are being removed from. |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | The keys for the tags to be removed from the medical imaging resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_healthimaging/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_healthimaging/core/results.py)&#91;dict&#91;str, Any&#93;, [UntagResourceErrorBody](amazon_healthimaging/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_healthimaging/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_healthimaging/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_healthimaging/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_healthimaging/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_healthimaging/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_healthimaging/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_healthimaging/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

