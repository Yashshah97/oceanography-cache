import unittest
from oceanography_cache import cache

class TestOceanographyCache(unittest.TestCase):

    def test_init(self):
        cache_obj = cache.OceanographyCache(maxsize=100, ttl=3600)
        self.assertEqual(cache_obj.maxsize, 100)
        self.assertEqual(cache_obj.ttl, 3600)

    def test_get(self):
        cache_obj = cache.OceanographyCache(maxsize=100, ttl=3600)
        cache_obj.set('key', 'value')
        self.assertEqual(cache_obj.get('key'), 'value')

    def test_set(self):
        cache_obj = cache.OceanographyCache(maxsize=100, ttl=3600)
        cache_obj.set('key', 'value')
        self.assertIn('key', cache_obj.cache)

    def test_clear(self):
        cache_obj = cache.OceanographyCache(maxsize=100, ttl=3600)
        cache_obj.set('key1', 'value1')
        cache_obj.set('key2', 'value2')
        cache_obj.clear()
        self.assertEqual(len(cache_obj.cache), 0)

if __name__ == '__main__':
    unittest.main()
