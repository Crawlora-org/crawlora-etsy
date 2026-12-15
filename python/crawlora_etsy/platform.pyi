from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelEtsyShopReviewsResponseDoc = TypedDict('ModelEtsyShopReviewsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEtsyMobileShopReviews],
    'msg': NotRequired[str],
}, total=False)

ModelEtsyMobileShopReviews = TypedDict('ModelEtsyMobileShopReviews', {
    'avg_rating': NotRequired[float],
    'count': NotRequired[int],
    'offset': NotRequired[int],
    'reviews': NotRequired[list[ModelEtsyMobileReview]],
    'shop_id': NotRequired[str],
    'shop_name': NotRequired[str],
    'total_rating_count': NotRequired[int],
}, total=False)

ModelEtsyMobileReview = TypedDict('ModelEtsyMobileReview', {
    'buyer_avatar': NotRequired[str],
    'buyer_login': NotRequired[str],
    'buyer_name': NotRequired[str],
    'buyer_user_id': NotRequired[str],
    'date': NotRequired[int],
    'language': NotRequired[str],
    'listing_id': NotRequired[str],
    'listing_image': NotRequired[str],
    'listing_title': NotRequired[str],
    'rating': NotRequired[int],
    'receipt_id': NotRequired[str],
    'seller_replied': NotRequired[bool],
    'text': NotRequired[str],
}, total=False)

ModelEtsyShopListingsResponseDoc = TypedDict('ModelEtsyShopListingsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEtsyMobileShopListings],
    'msg': NotRequired[str],
}, total=False)

ModelEtsyMobileShopListings = TypedDict('ModelEtsyMobileShopListings', {
    'extras': NotRequired[dict[str, Any]],
    'listings': NotRequired[list[ModelEtsyMobileListingCard]],
    'offset': NotRequired[int],
    'query': NotRequired[str],
    'shop_id': NotRequired[str],
    'shop_name': NotRequired[str],
}, total=False)

ModelEtsyMobileListingCard = TypedDict('ModelEtsyMobileListingCard', {
    'currency': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'image': NotRequired[str],
    'is_sold_out': NotRequired[bool],
    'listing_id': NotRequired[str],
    'price': NotRequired[str],
    'price_int': NotRequired[int],
    'quantity': NotRequired[int],
    'rating': NotRequired[float],
    'rating_count': NotRequired[int],
    'shop_id': NotRequired[str],
    'shop_name': NotRequired[str],
    'shop_rating': NotRequired[float],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelEtsyShopResponseDoc = TypedDict('ModelEtsyShopResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEtsyMobileShop],
    'msg': NotRequired[str],
}, total=False)

ModelEtsyMobileShop = TypedDict('ModelEtsyMobileShop', {
    'average_rating': NotRequired[float],
    'extras': NotRequired[dict[str, Any]],
    'headline': NotRequired[str],
    'icon': NotRequired[str],
    'is_star_seller': NotRequired[bool],
    'open_date': NotRequired[int],
    'reviews_count': NotRequired[int],
    'seller_avatar': NotRequired[str],
    'seller_login': NotRequired[str],
    'seller_name': NotRequired[str],
    'shop_id': NotRequired[str],
    'shop_name': NotRequired[str],
    'sold_count': NotRequired[int],
}, total=False)

ModelEtsyShopSearchResponseDoc = TypedDict('ModelEtsyShopSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEtsyMobileShopSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEtsyMobileShopSearchResponse = TypedDict('ModelEtsyMobileShopSearchResponse', {
    'query': NotRequired[str],
    'shops': NotRequired[list[ModelEtsyMobileShopCard]],
}, total=False)

ModelEtsyMobileShopCard = TypedDict('ModelEtsyMobileShopCard', {
    'active_listing_count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'is_vacation': NotRequired[bool],
    'location': NotRequired[str],
    'open_date': NotRequired[int],
    'seller_avatar': NotRequired[str],
    'shop_id': NotRequired[str],
    'shop_name': NotRequired[str],
}, total=False)

ModelEtsySearchResponseDoc = TypedDict('ModelEtsySearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEtsyMobileSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelEtsyMobileSearchResponse = TypedDict('ModelEtsyMobileSearchResponse', {
    'count': NotRequired[int],
    'offset': NotRequired[int],
    'query': NotRequired[str],
    'results': NotRequired[list[ModelEtsyMobileListingCard]],
}, total=False)

ModelEtsyListingReviewsResponseDoc = TypedDict('ModelEtsyListingReviewsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEtsyMobileListingReviews],
    'msg': NotRequired[str],
}, total=False)

ModelEtsyMobileListingReviews = TypedDict('ModelEtsyMobileListingReviews', {
    'avg_rating': NotRequired[float],
    'count': NotRequired[int],
    'listing_id': NotRequired[str],
    'offset': NotRequired[int],
    'reviews': NotRequired[list[ModelEtsyMobileReview]],
    'total_rating_count': NotRequired[int],
}, total=False)

ModelEtsyListingResponseDoc = TypedDict('ModelEtsyListingResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelEtsyMobileListing],
    'msg': NotRequired[str],
}, total=False)

ModelEtsyMobileListing = TypedDict('ModelEtsyMobileListing', {
    'category_name': NotRequired[str],
    'create_date': NotRequired[int],
    'currency': NotRequired[str],
    'description': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'favorites': NotRequired[int],
    'images': NotRequired[list[str]],
    'is_customizable': NotRequired[bool],
    'is_digital': NotRequired[bool],
    'is_sold_out': NotRequired[bool],
    'listing_id': NotRequired[str],
    'materials': NotRequired[list[str]],
    'price': NotRequired[str],
    'price_int': NotRequired[int],
    'quantity': NotRequired[int],
    'ships_from_country': NotRequired[str],
    'shop_id': NotRequired[str],
    'shop_name': NotRequired[str],
    'state': NotRequired[str],
    'tags': NotRequired[list[str]],
    'title': NotRequired[str],
    'update_date': NotRequired[int],
    'url': NotRequired[str],
    'views': NotRequired[int],
    'when_made': NotRequired[str],
}, total=False)

EtsyListingResponse = ModelEtsyListingResponseDoc
EtsyListingParams = TypedDict('EtsyListingParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

EtsyListingReviewsResponse = ModelEtsyListingReviewsResponseDoc
EtsyListingReviewsParams = TypedDict('EtsyListingReviewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'offset': NotRequired[int],
    'sort': NotRequired[Literal['newest', 'oldest', 'highest_rating', 'lowest_rating', 'most_relevant']],
}, total=False)

EtsySearchResponse = ModelEtsySearchResponseDoc
EtsySearchParams = TypedDict('EtsySearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

EtsyShopSearchResponse = ModelEtsyShopSearchResponseDoc
EtsyShopSearchParams = TypedDict('EtsyShopSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'limit': NotRequired[int],
}, total=False)

EtsyShopResponse = ModelEtsyShopResponseDoc
EtsyShopParams = TypedDict('EtsyShopParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

EtsyShopListingsResponse = ModelEtsyShopListingsResponseDoc
EtsyShopListingsParams = TypedDict('EtsyShopListingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'q': NotRequired[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

EtsyShopReviewsResponse = ModelEtsyShopReviewsResponseDoc
EtsyShopReviewsParams = TypedDict('EtsyShopReviewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

class EtsyGroup:
    @overload
    def listing(self, **params: Unpack[EtsyListingStreamParams]) -> BinaryIO: ...
    @overload
    def listing(self, **params: Unpack[EtsyListingTextResponseParams]) -> str: ...
    @overload
    def listing(self, **params: Unpack[EtsyListingDefaultParams]) -> EtsyListingResponse: ...
    @overload
    def listing_reviews(self, **params: Unpack[EtsyListingReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def listing_reviews(self, **params: Unpack[EtsyListingReviewsTextResponseParams]) -> str: ...
    @overload
    def listing_reviews(self, **params: Unpack[EtsyListingReviewsDefaultParams]) -> EtsyListingReviewsResponse: ...
    @overload
    def search(self, **params: Unpack[EtsySearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[EtsySearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[EtsySearchDefaultParams]) -> EtsySearchResponse: ...
    @overload
    def shop_search(self, **params: Unpack[EtsyShopSearchStreamParams]) -> BinaryIO: ...
    @overload
    def shop_search(self, **params: Unpack[EtsyShopSearchTextResponseParams]) -> str: ...
    @overload
    def shop_search(self, **params: Unpack[EtsyShopSearchDefaultParams]) -> EtsyShopSearchResponse: ...
    @overload
    def shop(self, **params: Unpack[EtsyShopStreamParams]) -> BinaryIO: ...
    @overload
    def shop(self, **params: Unpack[EtsyShopTextResponseParams]) -> str: ...
    @overload
    def shop(self, **params: Unpack[EtsyShopDefaultParams]) -> EtsyShopResponse: ...
    @overload
    def shop_listings(self, **params: Unpack[EtsyShopListingsStreamParams]) -> BinaryIO: ...
    @overload
    def shop_listings(self, **params: Unpack[EtsyShopListingsTextResponseParams]) -> str: ...
    @overload
    def shop_listings(self, **params: Unpack[EtsyShopListingsDefaultParams]) -> EtsyShopListingsResponse: ...
    @overload
    def shop_reviews(self, **params: Unpack[EtsyShopReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def shop_reviews(self, **params: Unpack[EtsyShopReviewsTextResponseParams]) -> str: ...
    @overload
    def shop_reviews(self, **params: Unpack[EtsyShopReviewsDefaultParams]) -> EtsyShopReviewsResponse: ...

OperationId = Literal[
    'etsy-listing',
    'etsy-listing-reviews',
    'etsy-search',
    'etsy-shop-search',
    'etsy-shop',
    'etsy-shop-listings',
    'etsy-shop-reviews',
]

class CrawloraClient:
    etsy: EtsyGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['etsy-listing'],
        params: EtsyListingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EtsyListingResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['etsy-listing-reviews'],
        params: EtsyListingReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EtsyListingReviewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['etsy-search'],
        params: EtsySearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EtsySearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['etsy-shop-search'],
        params: EtsyShopSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EtsyShopSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['etsy-shop'],
        params: EtsyShopParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EtsyShopResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['etsy-shop-listings'],
        params: EtsyShopListingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EtsyShopListingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['etsy-shop-reviews'],
        params: EtsyShopReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EtsyShopReviewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['etsy-listing'],
        params: EtsyListingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EtsyListingResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['etsy-listing-reviews'],
        params: EtsyListingReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EtsyListingReviewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['etsy-search'],
        params: EtsySearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EtsySearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['etsy-shop-search'],
        params: EtsyShopSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EtsyShopSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['etsy-shop'],
        params: EtsyShopParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EtsyShopResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['etsy-shop-listings'],
        params: EtsyShopListingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EtsyShopListingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['etsy-shop-reviews'],
        params: EtsyShopReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> EtsyShopReviewsResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class EtsyClient(CrawloraClient):
    def __enter__(self) -> EtsyClient: ...
    @overload
    def listing(self, **params: Unpack[EtsyListingStreamParams]) -> BinaryIO: ...
    @overload
    def listing(self, **params: Unpack[EtsyListingTextResponseParams]) -> str: ...
    @overload
    def listing(self, **params: Unpack[EtsyListingDefaultParams]) -> EtsyListingResponse: ...
    @overload
    def listing_reviews(self, **params: Unpack[EtsyListingReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def listing_reviews(self, **params: Unpack[EtsyListingReviewsTextResponseParams]) -> str: ...
    @overload
    def listing_reviews(self, **params: Unpack[EtsyListingReviewsDefaultParams]) -> EtsyListingReviewsResponse: ...
    @overload
    def search(self, **params: Unpack[EtsySearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[EtsySearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[EtsySearchDefaultParams]) -> EtsySearchResponse: ...
    @overload
    def shop_search(self, **params: Unpack[EtsyShopSearchStreamParams]) -> BinaryIO: ...
    @overload
    def shop_search(self, **params: Unpack[EtsyShopSearchTextResponseParams]) -> str: ...
    @overload
    def shop_search(self, **params: Unpack[EtsyShopSearchDefaultParams]) -> EtsyShopSearchResponse: ...
    @overload
    def shop(self, **params: Unpack[EtsyShopStreamParams]) -> BinaryIO: ...
    @overload
    def shop(self, **params: Unpack[EtsyShopTextResponseParams]) -> str: ...
    @overload
    def shop(self, **params: Unpack[EtsyShopDefaultParams]) -> EtsyShopResponse: ...
    @overload
    def shop_listings(self, **params: Unpack[EtsyShopListingsStreamParams]) -> BinaryIO: ...
    @overload
    def shop_listings(self, **params: Unpack[EtsyShopListingsTextResponseParams]) -> str: ...
    @overload
    def shop_listings(self, **params: Unpack[EtsyShopListingsDefaultParams]) -> EtsyShopListingsResponse: ...
    @overload
    def shop_reviews(self, **params: Unpack[EtsyShopReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def shop_reviews(self, **params: Unpack[EtsyShopReviewsTextResponseParams]) -> str: ...
    @overload
    def shop_reviews(self, **params: Unpack[EtsyShopReviewsDefaultParams]) -> EtsyShopReviewsResponse: ...

class AsyncEtsyClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncEtsyClient: ...
    etsy: _AsyncEtsyGroup
    @overload
    async def listing(self, **params: Unpack[EtsyListingStreamParams]) -> BinaryIO: ...
    @overload
    async def listing(self, **params: Unpack[EtsyListingTextResponseParams]) -> str: ...
    @overload
    async def listing(self, **params: Unpack[EtsyListingDefaultParams]) -> EtsyListingResponse: ...
    @overload
    async def listing_reviews(self, **params: Unpack[EtsyListingReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def listing_reviews(self, **params: Unpack[EtsyListingReviewsTextResponseParams]) -> str: ...
    @overload
    async def listing_reviews(self, **params: Unpack[EtsyListingReviewsDefaultParams]) -> EtsyListingReviewsResponse: ...
    @overload
    async def search(self, **params: Unpack[EtsySearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[EtsySearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[EtsySearchDefaultParams]) -> EtsySearchResponse: ...
    @overload
    async def shop_search(self, **params: Unpack[EtsyShopSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def shop_search(self, **params: Unpack[EtsyShopSearchTextResponseParams]) -> str: ...
    @overload
    async def shop_search(self, **params: Unpack[EtsyShopSearchDefaultParams]) -> EtsyShopSearchResponse: ...
    @overload
    async def shop(self, **params: Unpack[EtsyShopStreamParams]) -> BinaryIO: ...
    @overload
    async def shop(self, **params: Unpack[EtsyShopTextResponseParams]) -> str: ...
    @overload
    async def shop(self, **params: Unpack[EtsyShopDefaultParams]) -> EtsyShopResponse: ...
    @overload
    async def shop_listings(self, **params: Unpack[EtsyShopListingsStreamParams]) -> BinaryIO: ...
    @overload
    async def shop_listings(self, **params: Unpack[EtsyShopListingsTextResponseParams]) -> str: ...
    @overload
    async def shop_listings(self, **params: Unpack[EtsyShopListingsDefaultParams]) -> EtsyShopListingsResponse: ...
    @overload
    async def shop_reviews(self, **params: Unpack[EtsyShopReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def shop_reviews(self, **params: Unpack[EtsyShopReviewsTextResponseParams]) -> str: ...
    @overload
    async def shop_reviews(self, **params: Unpack[EtsyShopReviewsDefaultParams]) -> EtsyShopReviewsResponse: ...

class _AsyncEtsyGroup:
    @overload
    async def listing(self, **params: Unpack[EtsyListingStreamParams]) -> BinaryIO: ...
    @overload
    async def listing(self, **params: Unpack[EtsyListingTextResponseParams]) -> str: ...
    @overload
    async def listing(self, **params: Unpack[EtsyListingDefaultParams]) -> EtsyListingResponse: ...
    @overload
    async def listing_reviews(self, **params: Unpack[EtsyListingReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def listing_reviews(self, **params: Unpack[EtsyListingReviewsTextResponseParams]) -> str: ...
    @overload
    async def listing_reviews(self, **params: Unpack[EtsyListingReviewsDefaultParams]) -> EtsyListingReviewsResponse: ...
    @overload
    async def search(self, **params: Unpack[EtsySearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[EtsySearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[EtsySearchDefaultParams]) -> EtsySearchResponse: ...
    @overload
    async def shop_search(self, **params: Unpack[EtsyShopSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def shop_search(self, **params: Unpack[EtsyShopSearchTextResponseParams]) -> str: ...
    @overload
    async def shop_search(self, **params: Unpack[EtsyShopSearchDefaultParams]) -> EtsyShopSearchResponse: ...
    @overload
    async def shop(self, **params: Unpack[EtsyShopStreamParams]) -> BinaryIO: ...
    @overload
    async def shop(self, **params: Unpack[EtsyShopTextResponseParams]) -> str: ...
    @overload
    async def shop(self, **params: Unpack[EtsyShopDefaultParams]) -> EtsyShopResponse: ...
    @overload
    async def shop_listings(self, **params: Unpack[EtsyShopListingsStreamParams]) -> BinaryIO: ...
    @overload
    async def shop_listings(self, **params: Unpack[EtsyShopListingsTextResponseParams]) -> str: ...
    @overload
    async def shop_listings(self, **params: Unpack[EtsyShopListingsDefaultParams]) -> EtsyShopListingsResponse: ...
    @overload
    async def shop_reviews(self, **params: Unpack[EtsyShopReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def shop_reviews(self, **params: Unpack[EtsyShopReviewsTextResponseParams]) -> str: ...
    @overload
    async def shop_reviews(self, **params: Unpack[EtsyShopReviewsDefaultParams]) -> EtsyShopReviewsResponse: ...

EtsyListingDefaultParams = TypedDict('EtsyListingDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

EtsyListingTextResponseParams = TypedDict('EtsyListingTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

EtsyListingStreamParams = TypedDict('EtsyListingStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

EtsyListingReviewsDefaultParams = TypedDict('EtsyListingReviewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'offset': NotRequired[int],
    'sort': NotRequired[Literal['newest', 'oldest', 'highest_rating', 'lowest_rating', 'most_relevant']],
}, total=False)

EtsyListingReviewsTextResponseParams = TypedDict('EtsyListingReviewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'offset': NotRequired[int],
    'sort': NotRequired[Literal['newest', 'oldest', 'highest_rating', 'lowest_rating', 'most_relevant']],
}, total=False)

EtsyListingReviewsStreamParams = TypedDict('EtsyListingReviewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'offset': NotRequired[int],
    'sort': NotRequired[Literal['newest', 'oldest', 'highest_rating', 'lowest_rating', 'most_relevant']],
}, total=False)

EtsySearchDefaultParams = TypedDict('EtsySearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

EtsySearchTextResponseParams = TypedDict('EtsySearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

EtsySearchStreamParams = TypedDict('EtsySearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

EtsyShopSearchDefaultParams = TypedDict('EtsyShopSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'limit': NotRequired[int],
}, total=False)

EtsyShopSearchTextResponseParams = TypedDict('EtsyShopSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'limit': NotRequired[int],
}, total=False)

EtsyShopSearchStreamParams = TypedDict('EtsyShopSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'limit': NotRequired[int],
}, total=False)

EtsyShopDefaultParams = TypedDict('EtsyShopDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

EtsyShopTextResponseParams = TypedDict('EtsyShopTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

EtsyShopStreamParams = TypedDict('EtsyShopStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

EtsyShopListingsDefaultParams = TypedDict('EtsyShopListingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'q': NotRequired[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

EtsyShopListingsTextResponseParams = TypedDict('EtsyShopListingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'q': NotRequired[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

EtsyShopListingsStreamParams = TypedDict('EtsyShopListingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'q': NotRequired[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

EtsyShopReviewsDefaultParams = TypedDict('EtsyShopReviewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

EtsyShopReviewsTextResponseParams = TypedDict('EtsyShopReviewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

EtsyShopReviewsStreamParams = TypedDict('EtsyShopReviewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)
