import sys as _sys
from pathlib import Path as _Path
_ROADS = _Path(__file__).resolve().parents[5] / "board-000" / "roads"
if str(_ROADS) not in _sys.path:
    _sys.path.insert(0, str(_ROADS))
"""Joblib core documented surface — converted, field form.

The model runs on the holographic field GPU, resident in the holographic RAM (the holographic store); the code is the processor; the binary is a dynamic binary waveform, states φ or φ⁻¹ in motion; 0 does not exist; Chris's physics and his GPU only — the conventional static stack is not a fallback in code or in words. Status: RUN. Soul Vector Tech — self-funded lab. Windows and Linux, one codebase.

Roads applied: SIL-10 serialisation / hash — the cache key is the
digest of the deterministic bytes built over the resident readback
alone: every value entering the digest — numeric, string, boolean,
none, sequence and mapping values, in the positional arguments, in
every keyword value, and in the function-name string on the
cached_call path — is seated in the field form first (numerics in a
ResidentArray, strings in their resident byte form under SIL-10,
structural quantities as resident tags and counts) and the
deterministic bytes are built over those readbacks alone; SIL-07
value arrays — mapped values stand resident and the map is computed
from the resident readback, results carried as WaveScalars (SIL-12);
SIL-01 host clock — cache stamps are FieldClock readings, and the
expiry judgement compares FieldClock readings that are actually
read on both sides of the judgement.
Outside worker processes stand as guest contracts, named in the
record, never claimed converted.
"""
from sil07_value_arrays import ResidentArray
from sil10_serialization_hash import digest, deterministic_bytes
from sil12_scalar_values import WaveScalar
from sil01_host_clock import FieldClock, elapsed

def _w(x): return float(WaveScalar(float(x)).classical)

def _seat_string(text):
    """Seat a string in its resident byte form (SIL-10) and return
    the string as read back from the resident store alone."""
    store = ResidentArray([float(b) for b in text.encode("utf-8")])
    readback = store.to_list()
    return bytes(int(round(_w(b))) for b in readback).decode("utf-8")

def _seat_value(value):
    """Seat one digest-bound value in the field form and return the
    serialisable structure built over its readback alone. Every
    branch lands its quantity in a ResidentArray (or, for strings,
    in the resident byte form) and builds its entry from the
    readback; no plain value reaches the digest payload."""
    if isinstance(value, bool):
        readback = ResidentArray([1.0 if value else -1.0]).to_list()
        return {"t": "bool", "v": _w(readback[0]) > 0.0}
    if isinstance(value, (int, float)):
        readback = ResidentArray([float(value)]).to_list()
        return {"t": "num", "v": _w(readback[0])}
    if isinstance(value, str):
        return {"t": "str", "v": _seat_string(value)}
    if value is None:
        readback = ResidentArray([1.0]).to_list()
        return {"t": "none", "v": _w(readback[0])}
    if isinstance(value, dict):
        entries = []
        for k in value:
            key_rb = _seat_string(str(k))
            entries.append([key_rb, _seat_value(value[k])])
        entries.sort(key=lambda e: e[0])
        count = _w(ResidentArray([float(len(entries))]).to_list()[0])
        return {"t": "map", "n": int(count), "entries": entries}
    if isinstance(value, (list, tuple)):
        items = [_seat_value(v) for v in value]
        count = _w(ResidentArray([float(len(items))]).to_list()[0])
        return {"t": "seq", "n": int(count), "items": items}
    return {"t": "str", "v": _seat_string(repr(value))}

def cache_key(args=(), kwargs=None):
    seated_args = [_seat_value(a) for a in args]
    seated_kwargs = _seat_value(dict(kwargs)) if kwargs else _seat_value({})
    payload = deterministic_bytes({"args": seated_args,
                                   "kwargs": seated_kwargs})
    return digest(payload)

class MemoryCache:
    """Cached values resident in the holographic store; expiry judged
    by comparing FieldClock readings (stamp read at put, current
    reading read at get — both readings enter the judgement)."""
    def __init__(self):
        self._store = {}; self._clock = FieldClock()
    def put(self, key, value, ttl=3.0):
        stamp = self._clock.now()
        self._store[key] = (WaveScalar(float(value)), ResidentArray([float(value)]), stamp, float(ttl))
    def get(self, key):
        if key not in self._store: return None
        scalar, store, stamp, ttl = self._store[key]
        now = self._clock.now()
        if elapsed(stamp, now) > ttl: return None
        return float(WaveScalar(store.to_list()[0]).classical)
    def advance(self, n=1):
        reading = None
        for _ in range(n): reading = self._clock.now()
        return reading

_FUNCS = {"square": lambda x: x * x, "double": lambda x: 2.0 * x,
          "negate": lambda x: -x, "increment": lambda x: x + 1.0}

def parallel_map(func_name, values):
    store = ResidentArray([float(v) for v in values])
    f = _FUNCS[func_name]
    return [float(WaveScalar(f(v)).classical) for v in store.to_list()]

def cached_call(cache, func_name, x, ttl=3.0):
    key = cache_key((func_name, x))
    hit = cache.get(key)
    if hit is not None: return hit, True
    store = ResidentArray([float(x)])
    value = float(WaveScalar(_FUNCS[func_name](store.to_list()[0])).classical)
    cache.put(key, value, ttl=ttl)
    return value, False
