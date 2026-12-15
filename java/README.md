# Crawlora Etsy API client for Java

The official Java client for Crawlora's hosted Etsy API. It exposes 7 endpoints covering marketplace listings, shops, product discovery, and reviews. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=etsy-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=etsy-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=etsy-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=etsy-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-etsy</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=etsy-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=etsy-java-console) to get an API key.

```java
import net.crawlora.etsy.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.search(Map.ofEntries(Map.entry("q", "ceramic mug"), Map.entry("limit", 3)));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Etsy API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-etsy/blob/main/docs/usage.md) also lists parameters and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/etsy/listing/{id}` | `etsy-listing` | Get Etsy listing detail |
| `GET` | `/etsy/listing/{id}/reviews` | `etsy-listing-reviews` | Get Etsy listing reviews |
| `GET` | `/etsy/search` | `etsy-search` | Search Etsy listings |
| `GET` | `/etsy/shop/search` | `etsy-shop-search` | Search Etsy shops |
| `GET` | `/etsy/shop/{id}` | `etsy-shop` | Get Etsy shop profile |
| `GET` | `/etsy/shop/{id}/listings` | `etsy-shop-listings` | Get an Etsy shop's listings |
| `GET` | `/etsy/shop/{id}/reviews` | `etsy-shop-reviews` | Get Etsy shop reviews |

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=etsy-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-etsy)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=etsy-java-api-docs)
