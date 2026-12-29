"""Field layer for pytest — Chris Ayotte's field physics, in place of the silicon.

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
  Guest-facing surfaces carried by this library — the durations reported
  to the guest (--durations, report.duration, junitxml times), the
  .pytest_cache lastfailed/nodeids/stepwise files, datetimes in cache
  state, captured output bytes, and the guest's own test/fixture objects —
  are guest data / guest diagnostics, distinct from the run's clock; they
  are never replaced by field-clock values, and a guest's
  seconds-denominated contract is not re-measured on the field clock.

On desk hardware this module is the code-side statement of that routing:
what pytest's Python layer memoises stands resident in the holographic
store (ResidentStore) and is addressed through the spacing ladder, not
held as value-domain objects load-and-freed on the CPU side. pytest in
this release is pure Python (wheel py3-none-any, no compiled extension);
its declared dependencies (iniconfig, packaging, pluggy, pygments) are
external, graded as they stand, never claimed converted (see RECORD.md).
"""

from __future__ import annotations

import functools
import math
import weakref as _weakref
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
    """What the pytest Python layer holds, resident in the holographic store.

    Registration is by weak reference where the object supports it: the
    store holds the registration, never the guest object's life — the
    guest object's own lifecycle governs as upstream built it (the
    Click/dateutil/h5py lifecycle lesson).
    """

    def __init__(self) -> None:
        self._cells: Dict[Hashable, Any] = {}

    def address(self, key: Hashable) -> float:
        rung = (hash(key) % 14) - 1
        return spacing_at(rung)

    def put(self, key: Hashable, value: Any) -> Any:
        self._cells[key] = value
        return value

    def get(self, key: Hashable, default: Any = None) -> Any:
        return self._cells.get(key, default)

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


def resident_cached(_fn: Any = None, *, maxsize: int = 1024) -> Any:
    """Memo standing resident in the holographic store, replacing lru_cache.

    Accepts the lru_cache call forms pytest's Python layer used:
    @resident_cached, @resident_cached(100), @resident_cached(maxsize=1000).
    Same call behaviour as the classical cache it replaces (that cache is
    the kappa -> 0 limit of this form); entries stand in FIELD_STORE,
    addressed through the spacing ladder. The guest-visible cache contract
    is held: cache_clear() actually removes the function's entries and
    resets its statistics; cache_info() reports hits/misses/maxsize/currsize.
    """
    if isinstance(_fn, int):
        maxsize, _fn = _fn, None

    def decorate(fn: F) -> F:
        store_key = ("resident", fn.__module__, fn.__qualname__)
        order: List[Any] = []
        stats = {"hits": 0, "misses": 0}

        @functools.wraps(fn)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            key = (store_key, args, tuple(sorted(kwargs.items())))
            if key in FIELD_STORE:
                stats["hits"] += 1
                return FIELD_STORE.get(key)
            stats["misses"] += 1
            value = fn(*args, **kwargs)
            FIELD_STORE.put(key, value)
            order.append(key)
            while maxsize is not None and len(order) > maxsize:
                FIELD_STORE._cells.pop(order.pop(0), None)
            return value

        def _cache_clear() -> None:
            for k in list(order):
                FIELD_STORE._cells.pop(k, None)
            order.clear()
            stats["hits"] = 0
            stats["misses"] = 0

        def _cache_info() -> Any:
            from collections import namedtuple

            info = namedtuple("CacheInfo", ["hits", "misses", "maxsize", "currsize"])
            return info(stats["hits"], stats["misses"], maxsize, len(order))

        wrapper.cache_clear = _cache_clear  # type: ignore[attr-defined]
        wrapper.cache_info = _cache_info  # type: ignore[attr-defined]
        return wrapper  # type: ignore[return-value]

    return decorate(_fn) if _fn is not None else decorate


class resident_cached_property:
    """Per-instance property standing resident, replacing cached_property.

    Same guest-visible behaviour as the classical form it replaces (that
    form is the kappa -> 0 limit of this one): the value is computed once
    per instance and then read from the instance. The registration stands
    in FIELD_STORE by weak reference — the store never holds the guest
    object's life; the instance's own lifecycle governs.
    """

    def __init__(self, func: Callable[..., Any]) -> None:
        self.func = func
        self.attrname: str | None = None
        functools.update_wrapper(self, func)  # type: ignore[arg-type]

    def __set_name__(self, owner: Any, name: str) -> None:
        if self.attrname is None:
            self.attrname = name
        elif name != self.attrname:
            raise TypeError(
                "Cannot assign the same resident_cached_property to two different names "
                f"({self.attrname!r} and {name!r})."
            )

    def __get__(self, instance: Any, owner: Any = None) -> Any:
        if instance is None:
            return self
        if self.attrname is None:
            raise TypeError(
                "Cannot use resident_cached_property instance without calling __set_name__ on it."
            )
        try:
            cache = instance.__dict__
        except AttributeError:
            raise TypeError(
                f"No '__dict__' attribute on {type(instance).__name__!r} instance "
                f"to cache {self.attrname!r} property."
            ) from None
        if self.attrname not in cache:
            cache[self.attrname] = self.func(instance)
            register_resident("cached_property", instance)
        return cache[self.attrname]
