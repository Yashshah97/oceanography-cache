import unittest
from oceanography_cache import store

class TestStore(unittest.TestCase):

    def test_ttl_store_get(self):
        ttl = 1
        store = store.TimeToLiveStore(ttl)
        key = 'test_key'
        value = 'test_value'
        store.set(key, value)
        self.assertEqual(store.get(key), value)

    def test_ttl_store_expired(self):
        ttl = 0.01
        store = store.TimeToLiveStore(ttl)
        key = 'test_key'
        value = 'test_value'
        store.set(key, value)
        time.sleep(1)  # wait for TTL to expire
        self.assertEqual(store.get(key), None)

    def test_lru_store_get(self):
        max_size = 10
        store = store.LeastRecentlyUsedStore(max_size)
        key = 'test_key'
        value = 'test_value'
        store.set(key, value)
        self.assertEqual(store.get(key), value)

    def test_lru_store_eviction(self):
        max_size = 1
        store = store.LeastRecentlyUsedStore(max_size)
        for i in range(10):
            key = f'test_key_{i}'
            value = 'test_value'
            store.set(key, value)

if __name__ == '__main__':
    unittest.main()
