import unittest
from collections import OrderedDict
from time import sleep

class TestOceanographyCache(unittest.TestCase):

    def test_cache(self):
        cache = OceanographyCache()
        cache.set('tide', 'high')
        self.assertEqual(cache.get('tide'), 'high')

    def test_ttl(self):
        cache = OceanographyCache(ttl=2)
        cache.set('tide', 'high')
        sleep(1)
        self.assertIsNone(cache.get('tide'))

    def test_lru(self):
        cache = OceanographyCache(maxsize=3)
        cache.set('tide', 'high')
        cache.set('current', 'fast')
        cache.set('salinity', 'low')
        cache.get('tide')  # move to end
        self.assertIsNone(cache.get('salinity'))

    def test_hit_rate(self):
        cache = OceanographyCache()
        cache.hit_rate = lambda: None
        cache._hit_count = 0
        cache.set('tide', 'high')
        self.assertEqual(cache.hit_rate(), 1)
        cache.get('tide')  # hit
        self.assertEqual(cache.hit_rate(), 2)

class OceanographyCache:
    def __init__(self, ttl=60, maxsize=None):
        self._cache = OrderedDict()
        self.ttl = ttl
        self.maxsize = maxsize

    def set(self, key, value):
        if key in self._cache:
            del self._cache[key]
        self._cache[key] = (value, time.time())
        if self.maxsize is not None and len(self._cache) > self.maxsize:
            self._cache.popitem(last=False)

    def get(self, key):
        if key not in self._cache or time.time() - self._cache[key][1] > self.ttl:
            return None
        value = self._cache[key][0]
        del self._cache[key]
        self._cache[key] = (value, time.time())
        return value

    @property
    def hit_rate(self):
        return lambda: len([k for k, v in self._cache.items() if v[1] > time.time() - self.ttl])

if __name__ == '__main__':
    unittest.main()
