import unittest
from oceanography_cache import ttl_store

class TestTTLStore(unittest.TestCase):

    def test_ttl_store_init(self):
        store = ttl_store.TTLStore()
        self.assertEqual(store.max_size, 1000)
        self.assertEqual(store.ttl, 60)

    def test_ttl_store_get_hit(self):
        store = ttl_store.TTLStore()
        store.set('key', 'value')
        self.assertEqual(store.get('key'), 'value')

    def test_ttl_store_get_miss(self):
        store = ttl_store.TTLStore()
        self.assertEqual(store.get('key', default='default'), 'default')

    def test_ttl_store_set(self):
        store = ttl_store.TTLStore()
        store.set('key', 'value')
        self.assertIn('key', store.data)

    def test_ttl_store_delete(self):
        store = ttl_store.TTLStore()
        store.set('key', 'value')
        store.delete('key')
        self.assertNotIn('key', store.data)

if __name__ == '__main__':
    unittest.main()
