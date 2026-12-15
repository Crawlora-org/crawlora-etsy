# @crawlora-org/etsy — Etsy API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Etsy API.
It exposes 7 API endpoints for marketplace listings, shops, product discovery, and reviews through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=etsy-javascript-homepage). It does not run a browser or scrape Etsy locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Etsy or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=etsy-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=etsy-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=etsy-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=etsy-javascript-pricing)

## Install

```sh
npm install @crawlora-org/etsy
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=etsy-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=etsy-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { EtsyClient } from "@crawlora-org/etsy";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new EtsyClient({ apiKey });
const result1 = await client.search({ q: "ceramic mug", limit: 3 });
console.log(result1);
const result2 = await client.shopSearch({ q: "ceramics", limit: 3 });
console.log(result2);
```

The client also exports `Client` as an alias for `EtsyClient`. Operation
methods are available directly in camelCase and through the `etsy`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-etsy/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-etsy/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Etsy API endpoints

This package exposes each route below as a direct method and through the `etsy` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-etsy/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/etsy/listing/{id}` | `etsy-listing` | Get Etsy listing detail |
| `GET` | `/etsy/listing/{id}/reviews` | `etsy-listing-reviews` | Get Etsy listing reviews |
| `GET` | `/etsy/search` | `etsy-search` | Search Etsy listings |
| `GET` | `/etsy/shop/search` | `etsy-shop-search` | Search Etsy shops |
| `GET` | `/etsy/shop/{id}` | `etsy-shop` | Get Etsy shop profile |
| `GET` | `/etsy/shop/{id}/listings` | `etsy-shop-listings` | Get an Etsy shop's listings |
| `GET` | `/etsy/shop/{id}/reviews` | `etsy-shop-reviews` | Get Etsy shop reviews |

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
