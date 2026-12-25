import unittest
from oceanography_cache import tests

class TestOceanographyCacheTests(unittest.TestCase):

    def test_test_cache(self):
        cache = tests.OceanographyCache()
        cache.set('tide', 'high')
        self.assertEqual(cache.get('tide'), 'high')

    def test_test_ttl(self):
        cache = tests.OceanographyCache(ttl=2)
        cache.set('tide', 'high')
        import time
        time.sleep(1)
        self.assertIsNone(cache.get('tide'))

    def test_test_lru(self):
        cache = tests.OceanographyCache(maxsize=3)
        cache.set('tide', 'high')
        cache.set('current', 'fast')
        cache.set('salinity', 'low')
        cache.get('tide')  # move to end
        self.assertIsNone(cache.get('salinity'))

    def test_test_hit_rate(self):
        cache = tests.OceanographyCache()
        cache.hit_rate = lambda: None
        cache._hit_count = 0
        cache.set('tide', 'high')
        self.assertEqual(cache.hit_rate(), 1)
        cache.get('tide')  # hit
        self.assertEqual(cache.hit_rate(), 2)

if __name__ == '__main__':
    unittest.main()
