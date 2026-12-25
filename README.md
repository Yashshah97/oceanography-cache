# Oceanography Smart Caching Layer

This smart caching layer is designed to optimize access to oceanographic data, efficiently storing and retrieving tidal, current, and salinity information for scientists and researchers. By utilizing a combination of memoization, time-to-live (TTL) expiration, and least-recently-used (LRU) eviction strategies, this system ensures fast and accurate data retrieval while minimizing storage needs. With comprehensive documentation and tests, it's ready to integrate into your next oceanography project.

## What makes it unique

Combines tide, current, and salinity data with a memoizing store with TTL, LRU eviction, and hit-rate stats — a niche where few ready-made tools exist.

## Features

- **`oceanography_cache/core.py`** — Memoizing store implementation
- **`oceanography_cache/store.py`** — TTL and LRU eviction strategies implementation
- **`oceanography_cache/cache.py`** — Cache interface with hit-rate statistics
- **`oceanography_cache/ttl_store.py`** — Time-To-Live (TTL) memoizing store implementation
- **`oceanography_cache/lru_store.py`** — Least Recently Used (LRU) eviction strategy implementation
- **`oceanography_cache/tests.py`** — Unit tests for the caching layer

## Tech stack

- **Python 3** — pure standard library, **zero external dependencies**
- **unittest** for the test suite (6/6 module suites passing)
- Local-first: no network calls, no API keys, runs anywhere Python runs

## How to run

```bash
git clone https://github.com/Yashshah97/oceanography-cache.git
cd oceanography-cache

# run the demo
python3 examples/demo.py

# run the tests
python3 -m unittest discover -s tests -t .
```

No installation step is needed — there is nothing to `pip install`.

## Project structure

```
oceanography-cache/
├── oceanography_cache/
│   ├── core.py
│   ├── store.py
│   ├── cache.py
│   ├── ttl_store.py
│   ├── lru_store.py
│   ├── tests.py
├── tests/               # unittest suite (verified passing)
├── examples/demo.py     # runnable demo (verified)
├── docs/
└── README.md
```

See [docs/PLAN.md](docs/PLAN.md) for the architecture and
[docs/usage.md](docs/usage.md) for API notes.

## About

Domain: **oceanography** · Archetype: **cache** ·
Built autonomously by JARVIS on 2026-12-25. MIT licensed.
