"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class EtsyClient(CrawloraClient):
    """Synchronous Etsy API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-etsy-python/0.1.0')
        super().__init__(*args, **kwargs)

    def listing(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('etsy-listing', params, response_type=response_type, timeout=timeout, headers=headers)

    def listing_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('etsy-listing-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('etsy-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def shop_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('etsy-shop-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def shop(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('etsy-shop', params, response_type=response_type, timeout=timeout, headers=headers)

    def shop_listings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('etsy-shop-listings', params, response_type=response_type, timeout=timeout, headers=headers)

    def shop_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('etsy-shop-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncEtsyClient(AsyncCrawloraClient):
    """Asynchronous Etsy API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-etsy-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def listing(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('etsy-listing', params, response_type=response_type, timeout=timeout, headers=headers)

    async def listing_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('etsy-listing-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    async def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('etsy-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def shop_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('etsy-shop-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def shop(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('etsy-shop', params, response_type=response_type, timeout=timeout, headers=headers)

    async def shop_listings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('etsy-shop-listings', params, response_type=response_type, timeout=timeout, headers=headers)

    async def shop_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('etsy-shop-reviews', params, response_type=response_type, timeout=timeout, headers=headers)
