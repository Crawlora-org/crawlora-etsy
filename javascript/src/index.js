import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class EtsyClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-etsy-js/0.1.0" });
    this["listing"] = (...args) => this.request("etsy-listing", ...args);
    this["listingReviews"] = (...args) => this.request("etsy-listing-reviews", ...args);
    this["search"] = (...args) => this.request("etsy-search", ...args);
    this["shopSearch"] = (...args) => this.request("etsy-shop-search", ...args);
    this["shop"] = (...args) => this.request("etsy-shop", ...args);
    this["shopListings"] = (...args) => this.request("etsy-shop-listings", ...args);
    this["shopReviews"] = (...args) => this.request("etsy-shop-reviews", ...args);
  }
}

export { EtsyClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default EtsyClient;
