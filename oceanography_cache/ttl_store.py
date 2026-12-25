from collections import OrderedDict
import time

class TTLStore:
    """
    Time-To-Live (TTL) memoizing store implementation.

    This class provides a simple and efficient way to cache data with a given TTL.
    It uses an ordered dictionary to keep track of the order in which items were added,
    allowing for LRU eviction. The hit-rate is also tracked and can be accessed via the
    `hit_rate` attribute.

    Attributes:
        max_size (int): Maximum number of items to store in the cache.
        ttl (int): Time-To-Live for each item in seconds.
        hit_count (int): Number of hits in the cache.
        miss_count (int): Number of misses in the cache.
        data (OrderedDict): The actual cache storage.

    Methods:
        get(key, default=None): Retrieve a value from the cache by key.
        set(key, value): Set a value in the cache with the given TTL.
        delete(key): Delete an item from the cache by key.
        clear(): Clear all items from the cache.
    """

    def __init__(self, max_size=1000, ttl=60):
        """
        Initialize the TTLStore instance.

        Args:
            max_size (int): Maximum number of items to store in the cache. Defaults to 1000.
            ttl (int): Time-To-Live for each item in seconds. Defaults to 60.
        """
        self.max_size = max_size
        self.ttl = ttl
        self.hit_count = 0
        self.miss_count = 0
        self.data = OrderedDict()

    def get(self, key, default=None):
        """
        Retrieve a value from the cache by key.

        Args:
            key (any): The key to retrieve.
            default (any, optional): Value to return if not found in the cache. Defaults to None.

        Returns:
            any: The cached value or the default value if not found.
        """
        now = time.time()
        if key in self.data and now - self.data[key][1] < self.ttl:
            self.hit_count += 1
            return self.data[key][0]
        else:
            self.miss_count += 1
            return default

    def set(self, key, value):
        """
        Set a value in the cache with the given TTL.

        Args:
            key (any): The key to store.
            value (any): The value to store.
        """
        now = time.time()
        if key in self.data and now - self.data[key][1] < self.ttl:
            del self.data[key]
        elif len(self.data) >= self.max_size:
            self.data.popitem(last=False)
        self.data[key] = (value, now)

    def delete(self, key):
        """
        Delete an item from the cache by key.

        Args:
            key (any): The key to delete.
        """
        if key in self.data:
            del self.data[key]

    def clear(self):
        """
        Clear all items from the cache.
        """
        self.data.clear()

    @property
    def hit_rate(self):
        """
        Get the hit-rate of the cache.

        Returns:
            float: The hit-rate as a percentage.
        """
        return (self.hit_count / (self.hit_count + self.miss_count)) * 100 if self.hit_count + self.miss_count > 0 else 0
