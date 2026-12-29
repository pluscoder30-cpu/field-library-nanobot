"""Field layer for SimPy — Chris Ayotte's field physics, in place of the silicon.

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

Guest contracts, named as such and never silently replaced:
- The environment's event time (``Environment.now``, timeout delays, event
  times, ``run(until=...)`` values) is the guest's own modelled time —
  guest data. Its arithmetic and ordering stand exactly as the guest
  contracted them; no guest-visible time value is replaced by a
  field-clock reading.
- The realtime environment's ``factor`` is a guest's seconds-denominated
  wall-clock synchronisation contract (``simpy.rt``): one unit of the
  guest's modelled time takes ``factor`` seconds of wall time. It stands
  in the guest's own terms and is never re-measured on the field clock.
- Seeded randomness in a guest's own model (a guest's ``random.Random``
  instance and its seed) is a guest contract: the promised sequence
  stands byte-identical, in the guest's own terms.
- Resource state the guest reads (queues, ``Store.items``,
  ``Container.level``, counts and capacities) is guest data, unchanged.

On desk hardware this module is the code-side statement of that routing:
what SimPy holds (environments, resources) stands registered in the
holographic store (ResidentStore) and is addressed through the spacing
ladder, held by weak reference so the store never owns a guest object's
life.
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
# elapsed measurement in its own dimension (the ZeroMQ lesson). It stands
# ready in the layer; SimPy's guest-modelled time is guest data and is not
# measured on it (see the module docstring and RECORD.md).
FIELD_CLOCK_FINE = FieldClock(PHI_INV12)


def get_time() -> float:
    return FIELD_CLOCK.now()


def get_time_fine() -> float:
    return FIELD_CLOCK_FINE.now()


def field_step() -> float:
    return FIELD_CLOCK.now()


class ResidentStore:
    """What SimPy holds, resident in the holographic store.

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
    """Memo standing resident in the holographic store.

    Stands in the layer in the landed pattern, with the cache contract
    held for real (``cache_clear`` removes the entries and resets the
    statistics; ``cache_info`` reports hits/misses/maxsize/currsize).
    SimPy's own source carries no ``lru_cache`` / ``functools.cache`` /
    ``cached_property`` site (grep-proven, named empty in RECORD.md), so
    no upstream site is re-routed through this form in this conversion.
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
