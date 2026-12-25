import unittest
from oceanography_cache import core

class TestOceanographyCache(unittest.TestCase):
    def test_init(self):
        cache = core.OceanographyCache()
        self.assertEqual(cache.max_size, 1000)
        self.assertEqual(cache.ttl, 60)

    def test_get(self):
        cache = core.OceanographyCache()
        value = 'test_value'
        cache.set('key', value)
        result = cache.get('key')
        self.assertEqual(result, value)

    def test_set(self):
        cache = core.OceanographyCache()
        value = 'test_value'
        cache.set('key', value)
        self.assertIn('key', cache.cache)

    def test_clear(self):
        cache = core.OceanographyCache()
        value = 'test_value'
        cache.set('key', value)
        cache.clear()
        self.assertEqual(cache.cache, {})

if __name__ == '__main__':
    unittest.main()
