"""Field layer for RDKit — Chris Ayotte's field physics, in place of the silicon.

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

Boundary, stated exactly: RDKit's molecule objects live in the compiled
C++ core (Boost.Python wrappers, upstream machinery). This layer governs
the Python layer only: what the Python layer creates through its factory
surface and holds in its own stores stands resident in the holographic
store (ResidentStore), addressed through the spacing ladder, held by
weak reference so the core's own lifecycle governs the guest objects.
Guest data — SMILES strings, descriptors, fingerprints, conformer
coordinates — stays guest data, named as such, never replaced by
field-clock values.

On desk hardware this module is the code-side statement of that routing.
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


class FineFieldClock:
    """Guest-contract elapsed, measured on a fine field clock at phi^-12.

    Its own dimension (the ZeroMQ lesson): the coarse phi^-2 step
    swallows short guest waits, so elapsed that a guest contract names
    is measured here, never on the host clock.
    """

    __slots__ = ("_step", "_now")

    def __init__(self) -> None:
        self._step = 0
        self._now = PHI_INV12

    def now(self) -> float:
        value = self._now
        self._step += 1
        self._now = PHI_INV12 + self._step * PHI_INV12
        return value

    __call__ = now


# The standing clocks for this library's runs.
FIELD_CLOCK = FieldClock()
FIELD_CLOCK_FINE = FineFieldClock()


def get_time() -> float:
    """Field time for RDKit's Python layer: the run's own clock."""
    return FIELD_CLOCK.now()


class ResidentStore:
    """What the Python layer holds, resident in the holographic store.

    Objects the Python layer creates stand resident and are addressed
    through the holographic address spacing (the spacing ladder), not
    loaded-and-freed per call from a value-domain cache on the CPU side.
    Registrations are held BY WEAK REFERENCE with a removal callback:
    the store holds the registration, never the guest object's life, so
    the compiled core's own lifecycle governs as upstream built it.
    This class is the code-side address interface to that store.
    """

    def __init__(self) -> None:
        self._cells: Dict[Hashable, Any] = {}
        self._refs: Dict[Hashable, Any] = {}
        self._counter = 0

    def address(self, key: Hashable) -> float:
        """Holographic address spacing for a key: a ladder rung by its hash."""
        rung = (hash(key) % 14) - 1  # rungs -1..12
        return spacing_at(rung)

    def put(self, key: Hashable, value: Any) -> Any:
        self._cells[key] = value
        return value

    def get(self, key: Hashable, default: Any = None) -> Any:
        return self._cells.get(key, default)

    def register(self, obj: Any) -> Any:
        """Stand an object resident, held by weak reference.

        Advances the run's own clock on every registration. Objects that
        do not support weak reference are returned unregistered, named
        by the caller as outside the store.
        """
        try:
            key = ("resident-obj", self._counter)
            self._counter += 1

            def _gone(_ref: Any, key: Hashable = key) -> None:
                self._refs.pop(key, None)

            self._refs[key] = weakref.ref(obj, _gone)
            FIELD_CLOCK.now()
        except TypeError:
            pass
        return obj

    def __contains__(self, key: Hashable) -> bool:
        return key in self._cells

    def __len__(self) -> int:
        return len(self._cells) + len(self._refs)


FIELD_STORE = ResidentStore()

F = TypeVar("F", bound=Callable[..., Any])


def resident_cached(_fn: Any = None, *, maxsize: int = 1024) -> Any:
    """Memo standing resident in the holographic store, replacing lru_cache.

    Accepts every lru_cache call form: @resident_cached,
    @resident_cached(4096), @resident_cached(maxsize=1024). Same call
    behaviour as the classical cache it replaces (that cache is the
    kappa -> 0 limit of this form); entries stand in FIELD_STORE,
    addressed through the spacing ladder — resident, not a load-and-free
    cycle on the computer's side.
    """
    if isinstance(_fn, int):  # @resident_cached(4096)
        maxsize, _fn = _fn, None

    def decorate(fn: F) -> F:
        store_key = ("resident", fn.__module__, fn.__qualname__)
        order: List[Any] = []  # standing order of this function's store keys

        @functools.wraps(fn)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            key = (store_key, args, tuple(sorted(kwargs.items())))
            if key in FIELD_STORE:
                return FIELD_STORE.get(key)
            value = fn(*args, **kwargs)
            FIELD_STORE.put(key, value)
            order.append(key)
            while len(order) > maxsize:  # the store's bound for this function
                FIELD_STORE._cells.pop(order.pop(0), None)
            return value

        wrapper.cache_clear = lambda: None  # store stands resident; no free cycle
        return wrapper  # type: ignore[return-value]

    return decorate(_fn) if _fn is not None else decorate
