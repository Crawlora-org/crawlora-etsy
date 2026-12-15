# Crawlora Etsy JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `7`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| etsy | `etsy.listing` | `etsy-listing` | `GET /etsy/listing/{id}` | `id` (path string required) | `ApiKeyAuth` | `EtsyListingResponse` |  |
| etsy | `etsy.listingReviews` | `etsy-listing-reviews` | `GET /etsy/listing/{id}/reviews` | `id` (path string required)<br>`offset` (query number)<br>`sort` (query "newest" \| "oldest" \| "highest_rating" \| "lowest_rating" \| "most_relevant") | `ApiKeyAuth` | `EtsyListingReviewsResponse` |  |
| etsy | `etsy.search` | `etsy-search` | `GET /etsy/search` | `q` (query string required)<br>`offset` (query number)<br>`limit` (query number) | `ApiKeyAuth` | `EtsySearchResponse` |  |
| etsy | `etsy.shopSearch` | `etsy-shop-search` | `GET /etsy/shop/search` | `q` (query string required)<br>`limit` (query number) | `ApiKeyAuth` | `EtsyShopSearchResponse` |  |
| etsy | `etsy.shop` | `etsy-shop` | `GET /etsy/shop/{id}` | `id` (path string required) | `ApiKeyAuth` | `EtsyShopResponse` |  |
| etsy | `etsy.shopListings` | `etsy-shop-listings` | `GET /etsy/shop/{id}/listings` | `id` (path string required)<br>`q` (query string)<br>`offset` (query number)<br>`limit` (query number) | `ApiKeyAuth` | `EtsyShopListingsResponse` |  |
| etsy | `etsy.shopReviews` | `etsy-shop-reviews` | `GET /etsy/shop/{id}/reviews` | `id` (path string required)<br>`offset` (query number)<br>`limit` (query number) | `ApiKeyAuth` | `EtsyShopReviewsResponse` |  |
