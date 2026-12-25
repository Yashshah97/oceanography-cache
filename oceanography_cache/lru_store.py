from collections import OrderedDict

class LRUCache:
    """
    A simple LRU cache with a fixed capacity.

    :param maxsize: The maximum size of the cache.
    """

    def __init__(self, maxsize):
        self.maxsize = maxsize
        self.cache = OrderedDict()

    def get(self, key):
        """
        Get an item from the cache.

        :param key: The key to look up in the cache.
        :return: The value associated with the key if it exists in the cache,
                 otherwise None.
        """
        try:
            value = self.cache.pop(key)
            self.cache[key] = value  # Move to end
            return value
        except KeyError:
            return None

    def set(self, key, value):
        """
        Set an item in the cache.

        :param key: The key to store in the cache.
        :param value: The value associated with the key.
        """
        try:
            self.cache.pop(key)
        except KeyError:
            pass
        if len(self.cache) >= self.maxsize:
            self.cache.popitem(last=False)
        self.cache[key] = value

    def __len__(self):
        return len(self.cache)

    def __contains__(self, key):
        return key in self.cache

    def keys(self):
        return list(self.cache.keys())

    def values(self):
        return list(self.cache.values())
