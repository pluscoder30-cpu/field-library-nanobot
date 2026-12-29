"""Joblib core documented surface — upstream-semantics side (plain form).

Parallel execution and computational caching at the documented surface:
a deterministic cache key over call arguments (serialisation / hash
leg), a memory cache whose expiry is judged on a plain tick counter,
and a parallel map over a value list. Plain values throughout.
Outside worker processes are the upstream side's own machinery and
stand outside this surface.
"""
import hashlib, json

def _canon(args, kwargs):
    return json.dumps([args, kwargs], sort_keys=True, default=repr).encode()

def cache_key(args=(), kwargs=None):
    return hashlib.sha256(_canon(list(args), kwargs or {})).hexdigest()

class MemoryCache:
    """Cached values with expiry judged on a plain tick counter."""
    def __init__(self):
        self._store = {}; self._tick = 0
    def _now(self):
        self._tick += 1; return self._tick
    def put(self, key, value, ttl=10):
        self._store[key] = (value, self._now(), ttl)
    def get(self, key):
        if key not in self._store: return None
        value, stamp, ttl = self._store[key]
        if self._now() - stamp > ttl: return None
        return value
    def advance(self, n=1):
        for _ in range(n): self._now()

_FUNCS = {"square": lambda x: x * x, "double": lambda x: 2.0 * x,
          "negate": lambda x: -x, "increment": lambda x: x + 1.0}

def parallel_map(func_name, values):
    f = _FUNCS[func_name]
    return [f(float(v)) for v in values]

def cached_call(cache, func_name, x, ttl=10):
    key = cache_key((func_name, x))
    hit = cache.get(key)
    if hit is not None: return hit, True
    value = _FUNCS[func_name](float(x))
    cache.put(key, value, ttl=ttl)
    return value, False
