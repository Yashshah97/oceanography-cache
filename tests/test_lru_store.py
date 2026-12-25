import unittest
from oceanography_cache import lru_store

class TestLRUCache(unittest.TestCase):

    def test_init(self):
        cache = lru_store.LRUCache(10)
        self.assertEqual(len(cache), 0)

    def test_get(self):
        cache = lru_store.LRUCache(10)
        cache.set('key', 'value')
        self.assertEqual(cache.get('key'), 'value')

    def test_set(self):
        cache = lru_store.LRUCache(10)
        cache.set('key', 'value')
        self.assertEqual(len(cache), 1)

    def test_len(self):
        cache = lru_store.LRUCache(10)
        cache.set('key', 'value')
        self.assertEqual(len(cache), 1)

    def test_contains(self):
        cache = lru_store.LRUCache(10)
        cache.set('key', 'value')
        self.assertTrue('key' in cache)

    def test_keys(self):
        cache = lru_store.LRUCache(10)
        cache.set('key1', 'value1')
        cache.set('key2', 'value2')
        self.assertEqual(cache.keys(), ['key1', 'key2'])

    def test_values(self):
        cache = lru_store.LRUCache(10)
        cache.set('key1', 'value1')
        cache.set('key2', 'value2')
        self.assertEqual(cache.values(), ['value1', 'value2'])

if __name__ == '__main__':
    unittest.main()
