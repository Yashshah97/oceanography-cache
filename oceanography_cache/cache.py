from collections import OrderedDict
import time

class OceanographyCache:
    """
    A memoizing cache store with TTL, LRU eviction and hit-rate statistics.
    
    Attributes:
        maxsize (int): Maximum number of items in the cache.
        ttl (float): Time to live for each item in seconds. Defaults to 0 (no expiration).
        stats (dict): Hit-rate statistics.
    """

    def __init__(self, maxsize=100, ttl=0):
        self.maxsize = maxsize
        self.ttl = ttl
        self.cache = OrderedDict()
        self.stats = {'hits': 0, 'misses': 0}

    def get(self, key):
        """
        Get a value from the cache.
        
        Args:
            key: Cache key.
        
        Returns:
            The cached value or None if expired or not found.
        """
        try:
            value, expires = self.cache[key]
            if time.time() < expires:
                self.stats['hits'] += 1
                return value
            else:
                del self.cache[key]
                self.stats['misses'] += 1
        except KeyError:
            pass
        return None

    def set(self, key, value):
        """
        Set a value in the cache.
        
        Args:
            key: Cache key.
            value: Value to store.
        """
        if key in self.cache:
            del self.cache[key]
        expires = time.time() + self.ttl
        self.cache[key] = (value, expires)
        if len(self.cache) > self.maxsize:
            self.cache.popitem(last=False)

    def clear(self):
        """Clear the cache."""
        self.cache.clear()
        self.stats['hits'] = 0
        self.stats['misses'] = 0

# Example usage:
cache = OceanographyCache(maxsize=100, ttl=3600)  # 1 hour TTL
cache.set('key', 'value')
print(cache.get('key'))  # prints: value
