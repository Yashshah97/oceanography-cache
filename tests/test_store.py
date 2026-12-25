"""Smoke tests for store."""
import unittest

from oceanography_cache import store


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(store, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(store) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()
