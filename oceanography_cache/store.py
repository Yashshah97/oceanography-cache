from collections import OrderedDict

class TimeToLiveStore:
    """
    A memoizing store with TTL eviction strategy.

    Attributes:
        ttl (int): time to live in seconds
        data (OrderedDict): cache data
    """

    def __init__(self, ttl):
        """
        Initializes the store with a given TTL.
        """
        self.ttl = ttl
        self.data = OrderedDict()

    def get(self, key):
        """
        Retrieves a value from the cache.

        Args:
            key (str): cache key

        Returns:
            any: cached value or None if expired
        """
        if key in self.data and self.data[key][0] > time.time():
            return self.data.pop(key)[1]
        else:
            return None

    def set(self, key, value):
        """
        Sets a value in the cache with TTL.

        Args:
            key (str): cache key
            value (any): cached value
        """
        expires_at = time.time() + self.ttl
        self.data[key] = (expires_at, value)

class LeastRecentlyUsedStore:
    """
    A memoizing store with LRU eviction strategy.
    """

    def __init__(self, max_size):
        """
        Initializes the store with a given maximum size.

        Args:
            max_size (int): maximum cache size
        """
        self.max_size = max_size
        self.data = OrderedDict()

    def get(self, key):
        """
        Retrieves a value from the cache.

        Args:
            key (str): cache key

        Returns:
            any: cached value or None if not found
        """
        if key in self.data:
            value = self.data.pop(key)
            self.data[key] = value  # move to end to mark as recently used
            return value
        else:
            return None

    def set(self, key, value):
        """
        Sets a value in the cache with LRU eviction.

        Args:
            key (str): cache key
            value (any): cached value
        """
        if len(self.data) >= self.max_size:
            self.data.popitem(last=False)
        self.data[key] = value

import time
