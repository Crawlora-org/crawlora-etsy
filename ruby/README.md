# Crawlora Etsy API client for Ruby (`crawlora-etsy`)

This Ruby gem calls Crawlora's hosted Etsy API at `https://api.crawlora.net/api/v1`. It exposes 7 endpoints covering marketplace listings, shops, product discovery, and reviews; it does not call or scrape Etsy directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=etsy-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=etsy-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=etsy-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=etsy-ruby-pricing)

## Install

```ruby
gem "crawlora-etsy"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=etsy-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=etsy-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/etsy"

client = Crawlora::Etsy::Client.new
result = client.request("etsy-search", JSON.parse("{\"q\": \"ceramic mug\", \"limit\": 3}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 7 API operations.

```ruby
client = Crawlora::Etsy::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Etsy API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-etsy/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/etsy/listing/{id}` | `etsy-listing` | Get Etsy listing detail |
| `GET` | `/etsy/listing/{id}/reviews` | `etsy-listing-reviews` | Get Etsy listing reviews |
| `GET` | `/etsy/search` | `etsy-search` | Search Etsy listings |
| `GET` | `/etsy/shop/search` | `etsy-shop-search` | Search Etsy shops |
| `GET` | `/etsy/shop/{id}` | `etsy-shop` | Get Etsy shop profile |
| `GET` | `/etsy/shop/{id}/listings` | `etsy-shop-listings` | Get an Etsy shop's listings |
| `GET` | `/etsy/shop/{id}/reviews` | `etsy-shop-reviews` | Get Etsy shop reviews |

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=etsy-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=etsy-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-etsy) for account setup, the API operation reference, and release history.
