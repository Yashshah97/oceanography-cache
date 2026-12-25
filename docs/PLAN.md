# Architecture Plan

- `oceanography_cache/core.py` — Memoizing store implementation
- `oceanography_cache/store.py` — TTL and LRU eviction strategies implementation
- `oceanography_cache/cache.py` — Cache interface with hit-rate statistics
- `oceanography_cache/ttl_store.py` — Time-To-Live (TTL) memoizing store implementation
- `oceanography_cache/lru_store.py` — Least Recently Used (LRU) eviction strategy implementation
- `oceanography_cache/tests.py` — Unit tests for the caching layer
