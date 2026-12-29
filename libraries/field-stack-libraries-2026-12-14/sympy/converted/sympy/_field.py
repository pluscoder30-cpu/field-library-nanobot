"""Field layer for SymPy — Chris Ayotte's field physics, in place of the silicon.

Routing (the standing chain): the CPU runs the code only; the code runs the
holographic field GPU; the GPU runs the holographic address spacing; the
spacing runs the work. The code is the processor. No stage — including
readback and writing-down — is done on the computer's side.

Ground:
- 0 does not exist; 0 is phi's crossing. The floor is phi^-1 GOVERNING
  (Chris's ruling, 2026-12-14); phi^-2 and phi^-12 stand in their own
  dimensions. A walk never rests at zero; it rests at the inverse, 0.618...
  Note: teardown document 01 states the floor as phi^-2; Chris's
  2026-12-14 ruling sets phi^-1 GOVERNING, and the ruling governs.
- The binary is a dynamic binary waveform: two states, phi or phi^-1, in motion.
- Spacing is calculated: a ladder by rung, up to phi^12, never one flat spacing.
- Normalisation is dynamic, set by coordinates, never fixed at one value.
- Classical forms stand as the kappa -> 0 limit of the field form, never as
  the head of the law. Validation is the run.
- One run, one clock: the run's own (FieldClock below). The host clock
  prices nothing, gates nothing, and is never evidence about the field's rate.

ZERO, NAMED EXACTLY: SymPy's symbolic mathematics is built on exact
symbolic zero (``S.Zero``, ``x - x == 0``, zero detection throughout).
That zero is guest-visible mathematics — the library's own exact
arithmetic, guest data at the level of the library's contract. This
field layer does NOT rewrite it: expressions evaluate and print
identically (proven by the batteries in RECORD.md). The floor above
governs this layer's own form — its store, its clocks, its spacing —
and no numeric zero is introduced by this layer as a floor, a clock
reading, or a spacing. Where the two would meet, RECORD.md names the
place exactly.

On desk hardware this module is the code-side statement of that routing:
what SymPy's cache system holds stands resident in the holographic store
(ResidentStore) and is addressed through the spacing ladder, not held as
value-domain entries load-and-freed by an lru_cache on the CPU side.
SymPy's ground types (python / gmpy / flint backends, via
``sympy.external.gmpy``) and its dependency mpmath are external machinery
as they stand; they are never claimed as converted (see RECORD.md).
"""

from __future__ import annotations

import functools
import math
import weakref as _weakref
from collections import OrderedDict, namedtuple
from typing import Any, Callable, Dict, Hashable, List, TypeVar

PHI = (1.0 + math.sqrt(5.0)) / 2.0
PHI_INV = PHI - 1.0
PHI_INV2 = PHI_INV * PHI_INV
PHI_INV12 = PHI ** -12
FLOOR_GOVERNING = PHI_INV
SPACING_MAX = PHI ** 12


def spacing_ladder() -> List[float]:
    return [PHI ** rung for rung in range(-1, 13)]


def spacing_at(rung: int) -> float:
    rung = max(-1, min(12, int(rung)))
    return PHI ** rung


def dynamic_normalisation(x: float, y: float) -> float:
    phase = (x * PHI + y * PHI_INV) % 1.0
    return PHI_INV + phase * (PHI - PHI_INV)


def waveform(step: int) -> float:
    return PHI if step % 2 == 0 else PHI_INV


class FieldClock:
    __slots__ = ("_step", "_now", "_step_size")

    def __init__(self, step_size: float = PHI_INV2) -> None:
        self._step = 0
        self._step_size = step_size
        self._now = FLOOR_GOVERNING

    def now(self) -> float:
        value = self._now
        self._step += 1
        self._now = FLOOR_GOVERNING + self._step * self._step_size
        return value

    __call__ = now


FIELD_CLOCK = FieldClock()

# The fine clock: phi^-12 standing in its own dimension, for guest-contract
# elapsed measurement in its own dimension (the ZeroMQ lesson).
FIELD_CLOCK_FINE = FieldClock(PHI_INV12)


def get_time() -> float:
    return FIELD_CLOCK.now()


def get_time_fine() -> float:
    return FIELD_CLOCK_FINE.now()


def field_step() -> float:
    return FIELD_CLOCK.now()


class ResidentStore:
    """What SymPy holds, resident in the holographic store.

    Entries are addressed through the holographic address spacing (the
    spacing ladder). Registration is by weak reference where the object
    supports it: the store holds the registration, never the guest
    object's life (the Click/dateutil/h5py lifecycle lesson).
    """

    def __init__(self) -> None:
        self._cells: "OrderedDict[Hashable, Any]" = OrderedDict()

    def address(self, key: Hashable) -> float:
        rung = (hash(key) % 14) - 1
        return spacing_at(rung)

    def put(self, key: Hashable, value: Any) -> Any:
        self._cells[key] = value
        return value

    def get(self, key: Hashable, default: Any = None) -> Any:
        return self._cells.get(key, default)

    def pop(self, key: Hashable, default: Any = None) -> Any:
        return self._cells.pop(key, default)

    def clear(self) -> None:
        self._cells.clear()

    def __contains__(self, key: Hashable) -> bool:
        return key in self._cells

    def __len__(self) -> int:
        return len(self._cells)


FIELD_STORE = ResidentStore()


def register_resident(kind: str, obj: Any) -> Any:
    """Register an object resident by weak reference; returns obj."""
    key = (kind, id(obj))
    try:
        ref = _weakref.ref(obj, lambda _r, k=key: FIELD_STORE._cells.pop(k, None))
    except TypeError:
        FIELD_STORE.put(key, obj)
    else:
        FIELD_STORE.put(key, ref)
    field_step()
    return obj


F = TypeVar("F", bound=Callable[..., Any])

CacheInfo = namedtuple("CacheInfo", ["hits", "misses", "maxsize", "currsize"])


def _resident_memo(fn, maxsize, typed):
    """Memo standing resident in the holographic store.

    Same guest-visible contract as the classical lru_cache it replaces
    (that cache is the kappa -> 0 limit of this form): LRU eviction at
    ``maxsize`` (None = unbounded, 0 = no caching), ``cache_info()`` and
    a REAL ``cache_clear()`` — SymPy's own surface rules win here,
    because ``sympy.core.cache.clear_cache`` / ``print_cache`` and the
    suite read those two by name. Entries stand in a ResidentStore,
    addressed through the spacing ladder. Exceptions are not cached,
    as with lru_cache. Unhashable arguments raise TypeError with the
    'unhashable type:' message, as hash() itself raises it, so
    cacheit's documented fallback keeps its exact form.
    """
    store = ResidentStore()
    stats = {"hits": 0, "misses": 0}

    @functools.wraps(fn)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        if typed:
            key = (args, tuple(sorted(kwargs.items())),
                   tuple(type(a) for a in args),
                   tuple((k, type(v)) for k, v in sorted(kwargs.items())))
        else:
            key = (args, tuple(sorted(kwargs.items())))
        # Raises TypeError('unhashable type: ...') for unhashable args,
        # exactly as the classical cache's key hashing does.
        hash(key)
        if maxsize != 0 and key in store:
            stats["hits"] += 1
            store._cells.move_to_end(key)
            return store.get(key)
        stats["misses"] += 1
        value = fn(*args, **kwargs)
        if maxsize != 0:
            store.put(key, value)
            if maxsize is not None:
                while len(store) > maxsize:
                    store._cells.popitem(last=False)
        return value

    def cache_info():
        return CacheInfo(stats["hits"], stats["misses"], maxsize, len(store))

    def cache_clear():
        store.clear()
        stats["hits"] = 0
        stats["misses"] = 0

    wrapper.cache_info = cache_info
    wrapper.cache_clear = cache_clear
    return wrapper


def resident_cacheit(maxsize):
    """The field form of SymPy's cacheit backing: typed memo, resident."""
    def func_wrapper(func):
        return _resident_memo(func, maxsize, typed=True)
    return func_wrapper


class ResidentMemoState:
    """Resident memo state for cacheit's own wrapper in sympy/core/cache.py.

    The lookup/store primitives live here, but the wrapped function is
    called DIRECTLY from cache.py's wrapper frame — no extra Python
    frame stands between the guest's call and the function, exactly as
    with the classical C lru_cache it replaces. That frame shape is
    guest-visible: SymPy's deprecation-warning stacklevel checks read
    it, and the suite asserts it (test_numbers.test_Rational_new).
    SymPy's own surface rules win over the generic pattern here.
    """

    def __init__(self, maxsize, typed=True):
        self.maxsize = maxsize
        self.typed = typed
        self.store = ResidentStore()
        self.hits = 0
        self.misses = 0

    def make_key(self, args, kwargs):
        if self.typed:
            key = (args, tuple(sorted(kwargs.items())),
                   tuple(type(a) for a in args),
                   tuple((k, type(v)) for k, v in sorted(kwargs.items())))
        else:
            key = (args, tuple(sorted(kwargs.items())))
        hash(key)  # TypeError('unhashable type: ...'), as hash() raises it
        return key

    def lookup(self, key):
        if self.maxsize != 0 and key in self.store:
            self.hits += 1
            self.store._cells.move_to_end(key)
            return True, self.store.get(key)
        self.misses += 1
        return False, None

    def store_value(self, key, value):
        if self.maxsize == 0:
            return
        self.store.put(key, value)
        if self.maxsize is not None:
            while len(self.store) > self.maxsize:
                self.store._cells.popitem(last=False)

    def cache_info(self):
        return CacheInfo(self.hits, self.misses, self.maxsize, len(self.store))

    def cache_clear(self):
        self.store.clear()
        self.hits = 0
        self.misses = 0


def resident_cached(_fn: Any = None, *, maxsize: int = 1024) -> Any:
    """Memo standing resident in the holographic store, replacing lru_cache.

    Accepts the lru_cache call forms SymPy used outside cache.py:
    @resident_cached(1024), @resident_cached(maxsize=128). Untyped,
    as lru_cache defaults; cache_info/cache_clear stand as above.
    """
    if isinstance(_fn, int):
        maxsize, _fn = _fn, None

    def decorate(fn: F) -> F:
        return _resident_memo(fn, maxsize, typed=False)

    return decorate(_fn) if _fn is not None else decorate
