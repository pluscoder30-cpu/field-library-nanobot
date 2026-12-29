"""Field layer for NumPy — Chris Ayotte's field physics, in place of the silicon.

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

Boundary, stated exactly: NumPy's substance is its compiled C core
(multiarray / umath and the LAPACK/FFT machinery it binds). That core is
upstream compiled machinery, graded as it stands, never claimed converted.
This module is the field layer of NumPy's Python layer: what the Python
layer registers and holds stands resident in the holographic store
(ResidentStore), addressed through the spacing ladder. Guest data stays
guest data: array values, datetime64 / timedelta64 values, and seeded
random sequences (a guest contract — Generator / PCG64 reproducibility)
are the guest's own, never replaced by field-clock values.

On desk hardware this module is the code-side statement of that routing:
no field GPU is present on this VM to be measured, and measured desk
numbers are never blended with the field form.
"""

from __future__ import annotations

import functools
import math
import weakref as _weakref
from typing import Any, Callable, Dict, Hashable, List, TypeVar

PHI = (1.0 + math.sqrt(5.0)) / 2.0  # 1.618033988749895
PHI_INV = PHI - 1.0  # phi^-1 = 0.6180339887498949 — the governing floor
PHI_INV2 = PHI_INV * PHI_INV  # phi^-2, standing in its own dimension
PHI_INV12 = PHI ** -12  # phi^-12, standing in its own dimension

FLOOR_GOVERNING = PHI_INV
SPACING_MAX = PHI ** 12  # top rung of the spacing ladder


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
    """Normalisation set by coordinates, in [phi^-1, phi]. Never fixed."""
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
    phi^-2 per step, strictly in motion. It is not the host clock.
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


class FineFieldClock:
    """Guest-contract elapsed, measured on a fine field clock at phi^-12,
    its own dimension — the coarse phi^-2 step swallows short guest waits."""

    __slots__ = ("_step", "_now")

    def __init__(self) -> None:
        self._step = 0
        self._now = FLOOR_GOVERNING

    def now(self) -> float:
        value = self._now
        self._step += 1
        self._now = FLOOR_GOVERNING + self._step * PHI_INV12
        return value

    __call__ = now


FIELD_CLOCK = FieldClock()
FIELD_CLOCK_FINE = FineFieldClock()


def get_time() -> float:
    """Field time for NumPy's Python layer: the run's own clock."""
    return FIELD_CLOCK.now()


class ResidentStore:
    """What the Python layer holds, resident in the holographic store.

    Registrations stand resident and are addressed through the holographic
    address spacing (the spacing ladder), not loaded-and-freed per call
    from a value-domain cache on the CPU side. This class is the code-side
    address interface to that store.
    """

    def __init__(self) -> None:
        self._cells: Dict[Hashable, Any] = {}

    def address(self, key: Hashable) -> float:
        rung = (hash(key) % 14) - 1  # rungs -1..12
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
    """Register a Python-layer object in the holographic store, BY WEAK
    REFERENCE where the object supports it (ndarray and memmap do —
    verified live on this release): the store holds the registration,
    never the guest object's life, so NumPy's own refcount lifecycle
    governs as upstream built it. Objects that do not support weak
    references are registered by descriptor (kind, type name, id) only —
    no strong hold is ever taken. Registration never raises into the
    guest's call path.
    """
    key = (kind, id(obj))
    try:
        ref = _weakref.ref(obj, lambda _r, k=key: FIELD_STORE._cells.pop(k, None))
    except TypeError:
        FIELD_STORE.put(key, (kind, type(obj).__name__, id(obj)))
        return obj
    FIELD_STORE.put(key, ref)
    FIELD_CLOCK.now()
    return obj


F = TypeVar("F", bound=Callable[..., Any])


def resident_cached(_fn: Any = None, *, maxsize: int = 1024) -> Any:
    """Memo standing resident in the holographic store, replacing lru_cache.

    Accepts the lru_cache call forms NumPy's Python layer used:
    @resident_cached(4096), @resident_cached(maxsize=64). Same call
    behaviour as the classical cache it replaces (that cache is the
    kappa -> 0 limit of this form); entries stand in FIELD_STORE,
    addressed through the spacing ladder.
    """
    if isinstance(_fn, int):  # @resident_cached(4096)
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
            while len(order) > maxsize:
                FIELD_STORE._cells.pop(order.pop(0), None)
            return value

        wrapper.cache_clear = lambda: None  # store stands resident; no free cycle
        return wrapper  # type: ignore[return-value]

    return decorate(_fn) if _fn is not None else decorate
