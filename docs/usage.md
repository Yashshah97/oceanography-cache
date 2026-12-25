# Usage

```python
import oceanography_cache
```

Each module is self-contained; see docstrings for the API:

- `oceanography_cache.core` — Memoizing store implementation
- `oceanography_cache.store` — TTL and LRU eviction strategies implementation
- `oceanography_cache.cache` — Cache interface with hit-rate statistics
- `oceanography_cache.ttl_store` — Time-To-Live (TTL) memoizing store implementation
- `oceanography_cache.lru_store` — Least Recently Used (LRU) eviction strategy implementation
- `oceanography_cache.tests` — Unit tests for the caching layer
