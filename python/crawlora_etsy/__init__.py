"""Typed Etsy client for the Crawlora hosted API."""

from .platform import EtsyClient, AsyncEtsyClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = EtsyClient
AsyncClient = AsyncEtsyClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Etsy'
PLATFORM = 'etsy'
CONTRACT_REVISION = 'sha256:706e1b3b63f77afb494ecd8a65cee049e40332fa568dd7139b0ab6c8705c63ef'

__all__ = [
    "EtsyClient", "AsyncEtsyClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
