# Etsy clients for Crawlora

Official Crawlora client packages for the hosted Etsy API. Access 7 API endpoints covering marketplace listings, shops, product discovery, and reviews from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Etsy locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Etsy or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=etsy-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=etsy-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=etsy-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=etsy-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/etsy`](javascript/README.md)
- Python: [`crawlora-etsy`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-etsy`](go.mod)
- Ruby: [`crawlora-etsy`](ruby/README.md)
- Java: [`net.crawlora:crawlora-etsy:0.1.0`](java/README.md)
- PHP: [`crawlora/etsy`](php/README.md)
- Rust: [`crawlora-etsy`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=etsy-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=etsy-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=etsy-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 7 selected public Etsy API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/etsy/listing/{id}` | `etsy-listing` | Get Etsy listing detail |
| `GET` | `/etsy/listing/{id}/reviews` | `etsy-listing-reviews` | Get Etsy listing reviews |
| `GET` | `/etsy/search` | `etsy-search` | Search Etsy listings |
| `GET` | `/etsy/shop/search` | `etsy-shop-search` | Search Etsy shops |
| `GET` | `/etsy/shop/{id}` | `etsy-shop` | Get Etsy shop profile |
| `GET` | `/etsy/shop/{id}/listings` | `etsy-shop-listings` | Get an Etsy shop's listings |
| `GET` | `/etsy/shop/{id}/reviews` | `etsy-shop-reviews` | Get Etsy shop reviews |

## License

MIT. See [LICENSE](LICENSE).
