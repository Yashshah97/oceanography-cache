from collections import OrderedDict

class OceanographyCache:
    """
    A memoizing store with TTL, LRU eviction, and hit-rate stats.

    Attributes:
        max_size (int): Maximum number of items in the cache.
        ttl (int): Time to live for each item in seconds.
        stats (dict): Hit-rate statistics.
    """

    def __init__(self, max_size=1000, ttl=60):
        """
        Initialize the cache.

        Args:
            max_size (int): Maximum number of items in the cache.
            ttl (int): Time to live for each item in seconds.
        """
        self.max_size = max_size
        self.ttl = ttl
        self.stats = {'hits': 0, 'misses': 0}
        self.cache = OrderedDict()

    def get(self, key):
        """
        Get an item from the cache.

        Args:
            key (str): Key of the item to retrieve.

        Returns:
            The cached item or None if it's not found.
        """
        if key in self.cache:
            self.stats['hits'] += 1
            item = self.cache.pop(key)
            if time.time() - item[1] < self.ttl:
                self.cache[key] = item
            return item[0]
        else:
            self.stats['misses'] += 1
            return None

    def set(self, key, value):
        """
        Set an item in the cache.

        Args:
            key (str): Key of the item to store.
            value: The item's value.
        """
        if key in self.cache:
            self.cache.pop(key)
        elif len(self.cache) >= self.max_size:
            self.cache.popitem(last=False)
        self.stats['misses'] += 1
        self.cache[key] = (value, time.time())

    def clear(self):
        """
        Clear the cache.
        """
        self.cache.clear()
        self.stats['hits'] = 0
        self.stats['misses'] = 0

import time
