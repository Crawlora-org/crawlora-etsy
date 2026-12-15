# Crawlora Etsy Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `7`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| etsy | `etsy.listing` | `etsy-listing` | `GET /etsy/listing/{id}` | `id` (path String required) | `ApiKeyAuth` | `EtsyListingResponse` |  |
| etsy | `etsy.listing_reviews` | `etsy-listing-reviews` | `GET /etsy/listing/{id}/reviews` | `id` (path String required)<br>`offset` (query i64)<br>`sort` (query String enum{newest, oldest, highest_rating, lowest_rating, most_relevant}) | `ApiKeyAuth` | `EtsyListingReviewsResponse` |  |
| etsy | `etsy.search` | `etsy-search` | `GET /etsy/search` | `q` (query String required)<br>`offset` (query i64)<br>`limit` (query i64) | `ApiKeyAuth` | `EtsySearchResponse` |  |
| etsy | `etsy.shop_search` | `etsy-shop-search` | `GET /etsy/shop/search` | `q` (query String required)<br>`limit` (query i64) | `ApiKeyAuth` | `EtsyShopSearchResponse` |  |
| etsy | `etsy.shop` | `etsy-shop` | `GET /etsy/shop/{id}` | `id` (path String required) | `ApiKeyAuth` | `EtsyShopResponse` |  |
| etsy | `etsy.shop_listings` | `etsy-shop-listings` | `GET /etsy/shop/{id}/listings` | `id` (path String required)<br>`q` (query String)<br>`offset` (query i64)<br>`limit` (query i64) | `ApiKeyAuth` | `EtsyShopListingsResponse` |  |
| etsy | `etsy.shop_reviews` | `etsy-shop-reviews` | `GET /etsy/shop/{id}/reviews` | `id` (path String required)<br>`offset` (query i64)<br>`limit` (query i64) | `ApiKeyAuth` | `EtsyShopReviewsResponse` |  |
