# Crawlora Etsy API client for PHP (`crawlora/etsy`)

This PHP package calls Crawlora's hosted Etsy API at `https://api.crawlora.net/api/v1`. It exposes 7 endpoints covering marketplace listings, shops, product discovery, and reviews. It does not call or scrape Etsy directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=etsy-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=etsy-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=etsy-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=etsy-php-pricing)

## Install

```sh
composer require crawlora/etsy
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=etsy-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=etsy-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Etsy\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("etsy-search", ['q' => 'ceramic mug', 'limit' => 3]);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 7 API operations.

## Supported Etsy API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-etsy/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/etsy/listing/{id}` | `etsy-listing` | Get Etsy listing detail |
| `GET` | `/etsy/listing/{id}/reviews` | `etsy-listing-reviews` | Get Etsy listing reviews |
| `GET` | `/etsy/search` | `etsy-search` | Search Etsy listings |
| `GET` | `/etsy/shop/search` | `etsy-shop-search` | Search Etsy shops |
| `GET` | `/etsy/shop/{id}` | `etsy-shop` | Get Etsy shop profile |
| `GET` | `/etsy/shop/{id}/listings` | `etsy-shop-listings` | Get an Etsy shop's listings |
| `GET` | `/etsy/shop/{id}/reviews` | `etsy-shop-reviews` | Get Etsy shop reviews |

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=etsy-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=etsy-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-etsy). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-etsy/blob/main/docs/usage.md).
