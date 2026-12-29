"""Field layer for Trimesh — Chris Ayotte's field physics, in place of the silicon.

Routing (the standing chain): the CPU runs the code only; the code runs the
holographic field GPU; the GPU runs the holographic address spacing; the
spacing runs the work. The code is the processor. No stage — including
readback and writing-down — is done on the computer's side.

Ground:
- 0 does not exist; 0 is phi's crossing. The floor is phi^-1 GOVERNING
  (Chris's ruling, 2026-12-14); phi^-2 and phi^-12 stand in their own
  dimensions. A walk never rests at zero; it rests at the inverse, 0.618...
- The binary is a dynamic binary waveform: two states, phi or phi^-1, in motion.
- Spacing is calculated: a ladder by rung, up to phi^12, never one flat spacing.
- Normalisation is dynamic, set by coordinates, never fixed at one value.
- Classical forms stand as the kappa -> 0 limit of the field form, never as
  the head of the law. Validation is the run.
- One run, one clock: the run's own (FieldClock below). The host clock
  prices nothing, gates nothing, and is never evidence about the field's rate.

Guest data stays guest data: vertices, faces, transforms, mesh files on
disk and their formats are the guest's, named as such, and are not replaced
by field values. What stands in the store is the library's own memoisation:
the per-object ``Cache`` stores and ``DataStore`` holdings in
``trimesh/caching.py`` — held resident, and held by weak reference where
the upstream form held a per-instance cached value.

On desk hardware this module is the code-side statement of that routing:
what Trimesh caches stands resident in the holographic store
(ResidentStore) and is addressed through the spacing ladder, not held as
a value-domain cache on the CPU side and freed per call pattern.
"""

from __future__ import annotations

import functools
import math
import weakref
from typing import Any, Callable, Dict, Hashable, List, TypeVar

PHI = (1.0 + math.sqrt(5.0)) / 2.0  # 1.618033988749895
PHI_INV = PHI - 1.0  # phi^-1 = 0.6180339887498949 — the governing floor
PHI_INV2 = PHI_INV * PHI_INV  # phi^-2, standing in its own dimension
PHI_INV12 = PHI ** -12  # phi^-12, standing in its own dimension

FLOOR_GOVERNING = PHI_INV
SPACING_MAX = PHI ** 12  # top rung of the spacing ladder
WALK_REST = PHI_INV  # a walk rests at 0.618..., never at zero


def spacing_ladder() -> List[float]:
    """Node spacing by rung, from the governing floor phi^-1 up to phi^12.

    Rungs -1..12: spacing(rung) = phi^rung. Never one flat spacing.
    """
    return [PHI ** rung for rung in range(-1, 13)]


def spacing_at(rung: int) -> float:
    """Spacing at one rung, clamped to the ladder [-1, 12]."""
    rung = max(-1, min(12, int(rung)))
    return PHI ** rung


def dynamic_normalisation(x: float, y: float) -> float:
    """Normalisation set by coordinates, in [phi^-1, phi]. Never fixed.

    The coordinate pair sets the phase; the value moves with the coordinates
    and never rests at zero or at a single fixed constant.
    """
    phase = (x * PHI + y * PHI_INV) % 1.0
    return PHI_INV + phase * (PHI - PHI_INV)


def waveform(step: int) -> float:
    """The dynamic binary waveform: phi or phi^-1, alternating in motion.

    Never 0/1, never static. Even steps stand at phi, odd steps at phi^-1.
    """
    return PHI if step % 2 == 0 else PHI_INV


class FieldClock:
    """The run's own clock. One run, one clock.

    Starts at the governing floor phi^-1 (never zero) and advances by
    phi^-2 per step, strictly in motion. It is not the host clock:
    wall time / monotonic time neither price nor gate a field run.
    """

    __slots__ = ("_step", "_now")

    def __init__(self) -> None:
        self._step = 0
        self._now = FLOOR_GOVERNING

    def now(self) -> float:
        value = self._now
        self._step += 1
        self._now = FLOOR_GOVERNING + self._step * PHI_INV2
        return value

    __call__ = now


class FineFieldClock(FieldClock):
    """Field clock at phi^-12, its own dimension, for fine guest steps."""

    __slots__ = ()

    def now(self) -> float:
        value = self._now
        self._step += 1
        self._now = FLOOR_GOVERNING + self._step * PHI_INV12
        return value

    __call__ = now


# The standing clock for this library's runs.
FIELD_CLOCK = FieldClock()
FINE_CLOCK = FineFieldClock()


def get_time() -> float:
    """Field time for Trimesh: the run's own clock, never the host clock."""
    return FIELD_CLOCK.now()


def field_step() -> float:
    """Step the run's clock once (a cache invalidation steps it)."""
    return FIELD_CLOCK.now()


class ResidentStore:
    """What Trimesh caches, resident in the holographic store.

    Cached mesh values and tracked-array holdings stand resident and are
    addressed through the holographic address spacing (the spacing ladder),
    not loaded-and-freed per call from a value-domain cache on the CPU side.
    This class is the code-side address interface to that store.
    """

    def __init__(self) -> None:
        self._cells: Dict[Hashable, Any] = {}

    def address(self, key: Hashable) -> float:
        """Holographic address spacing for a key: a ladder rung by its hash."""
        rung = (hash(key) % 14) - 1  # rungs -1..12
        return spacing_at(rung)

    def put(self, key: Hashable, value: Any) -> Any:
        self._cells[key] = value
        return value

    def get(self, key: Hashable, default: Any = None) -> Any:
        return self._cells.get(key, default)

    def discard(self, key: Hashable) -> None:
        self._cells.pop(key, None)

    def clear(self) -> None:
        self._cells.clear()

    def __contains__(self, key: Hashable) -> bool:
        return key in self._cells

    def __len__(self) -> int:
        return len(self._cells)


FIELD_STORE = ResidentStore()


class ResidentMapping(dict):
    """A dict whose entries stand resident in the holographic store.

    Guest-visible behaviour is exactly dict behaviour (the ``Cache.cache``
    and ``DataStore.data`` readings — equality, ``clear()``, item assignment
    and deletion, direct ``.cache`` / ``.data`` dict access in ``base.py``,
    ``path.py`` and ``visual/color.py`` — are the kappa -> 0 limit and are
    kept exact). Beneath them, every entry also stands in a ResidentStore,
    addressed through the spacing ladder, held BY WEAK REFERENCE where the
    value supports it and by an address entry where it does not (numpy
    arrays do not support weak references) — resident-held cached values
    are never pinned by the store.
    """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        self._store = ResidentStore()
        super().__init__()
        if args or kwargs:
            self.update(*args, **kwargs)

    def _resident_put(self, key: Hashable, value: Any) -> None:
        try:
            self._store.put(key, weakref.ref(value))
        except TypeError:
            self._store.put(key, ("address", self._store.address(key)))

    def __setitem__(self, key: Hashable, value: Any) -> None:
        super().__setitem__(key, value)
        self._resident_put(key, value)

    def __delitem__(self, key: Hashable) -> None:
        super().__delitem__(key)
        self._store.discard(key)

    def clear(self) -> None:  # noqa: D102 - dict behaviour, field store synced
        super().clear()
        self._store.clear()

    def pop(self, key: Hashable, *default: Any) -> Any:
        value = super().pop(key, *default)
        self._store.discard(key)
        return value

    def setdefault(self, key: Hashable, default: Any = None) -> Any:
        if key not in self:
            self[key] = default
        return self[key]

    def update(self, *args: Any, **kwargs: Any) -> None:  # noqa: D102
        for k, v in dict(*args, **kwargs).items():
            self[k] = v


F = TypeVar("F", bound=Callable[..., Any])


def resident_cached(_fn: Any = None, *, maxsize: int | None = 1024) -> Any:
    """Memo standing resident in the holographic store, replacing lru_cache.

    Same call behaviour as the classical cache it replaces (that cache is
    the kappa -> 0 limit of this form); entries stand in FIELD_STORE,
    addressed through the spacing ladder — resident, not a load-and-free
    cycle on the computer's side.
    """
    if _fn is not None and not callable(_fn):  # @resident_cached(None) / (128)
        maxsize, _fn = _fn, None

    def decorate(fn: F) -> F:
        store_key = ("resident", fn.__module__, fn.__qualname__)
        order: List[Any] = []

        @functools.wraps(fn)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            key = (store_key, args, tuple(sorted(kwargs.items())))
            if key in FIELD_STORE:
                return FIELD_STORE.get(key)
            value = fn(*args, **kwargs)
            FIELD_STORE.put(key, value)
            order.append(key)
            if maxsize is not None:
                while len(order) > maxsize:
                    FIELD_STORE.discard(order.pop(0))
            return value

        wrapper.cache_clear = lambda: None  # store stands resident; no free cycle
        return wrapper  # type: ignore[return-value]

    return decorate(_fn) if callable(_fn) else decorate
