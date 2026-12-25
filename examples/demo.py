"""Demo for Oceanography Smart Caching Layer."""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

import oceanography_cache

print("Oceanography Smart Caching Layer", "v" + oceanography_cache.__version__)
print("modules:", [m for m in dir(oceanography_cache) if not m.startswith('_')])
