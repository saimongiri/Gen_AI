from time import sleep
from cachetools import TTLCache,cached
import requests
import logging
from threading import RLock

logger = logging.getLogger(__name__)

# Create Cache
joke_cache = TTLCache(
    maxsize=100,
    ttl=60
)

# LRU ,LFU and FIFO 
# IT uses maxsize only to store and remove when new info gets into
# Cache memory

# Thread-safe cache access
cache_lock = RLock()

# Create cached function
@cached(
    cache=joke_cache,
    lock=cache_lock
)
def get_random_joke():
    logger.info("Fetching joke from external API...")

    url = "https://api.chucknorris.io/jokes/random"

    response = requests.get(
        url,
        timeout=10
    )

    response.raise_for_status()
    return response.json()


print(get_random_joke())

sleep(30)

print(get_random_joke())