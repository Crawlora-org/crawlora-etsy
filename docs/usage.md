# Etsy API endpoint reference and client usage

This reference lists all 7 public Etsy API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/etsy`, `crawlora-etsy`, and `crawlora-etsy` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Etsy locally; Crawlora is independent from and not endorsed by Etsy or its owners.

The package tracks the public API contract revision `sha256:706e1b3b63f77afb494ecd8a65cee049e40332fa568dd7139b0ab6c8705c63ef` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `etsy`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `listing` | `listing` | `etsy.listing` | `GET /etsy/listing/{id}` | `id` (path, required) | Get Etsy listing detail |
| `listingReviews` | `listing_reviews` | `etsy.listing_reviews` | `GET /etsy/listing/{id}/reviews` | `id` (path, required), `offset` (query, optional), `sort` (query, optional; values: `newest`, `oldest`, `highest_rating`, `lowest_rating`, `most_relevant`) | Get Etsy listing reviews |
| `search` | `search` | `etsy.search` | `GET /etsy/search` | `q` (query, required), `offset` (query, optional), `limit` (query, optional) | Search Etsy listings |
| `shop` | `shop` | `etsy.shop` | `GET /etsy/shop/{id}` | `id` (path, required) | Get Etsy shop profile |
| `shopListings` | `shop_listings` | `etsy.shop_listings` | `GET /etsy/shop/{id}/listings` | `id` (path, required), `q` (query, optional), `offset` (query, optional), `limit` (query, optional) | Get an Etsy shop's listings |
| `shopReviews` | `shop_reviews` | `etsy.shop_reviews` | `GET /etsy/shop/{id}/reviews` | `id` (path, required), `offset` (query, optional), `limit` (query, optional) | Get Etsy shop reviews |
| `shopSearch` | `shop_search` | `etsy.shop_search` | `GET /etsy/shop/search` | `q` (query, required), `limit` (query, optional) | Search Etsy shops |

## Client forms

- JavaScript: import `EtsyClient` (also exported as `Client`) from `@crawlora-org/etsy`; use `new EtsyClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `EtsyClient` (also exported as `Client`) from `crawlora_etsy`; use `with EtsyClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncEtsyClient`, used with `async with` and `await`.
- Rust: add `crawlora-etsy` with Cargo; import `Client` and the generated operation parameter struct, then call `client.etsy.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-etsy/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
