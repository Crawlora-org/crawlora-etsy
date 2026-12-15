import os

from crawlora_etsy import EtsyClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with EtsyClient(api_key=api_key) as client:
    search = client.search(q='ceramic mug', limit=3)
    print('search', search)
    shop_search = client.shop_search(q='ceramics', limit=3)
    print('shop_search', shop_search)
