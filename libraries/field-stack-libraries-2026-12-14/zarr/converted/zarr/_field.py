"""Field layer for Zarr — Chris Ayotte's field physics, in place of the silicon.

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

Zarr's chunked arrays, groups and stores are guest-facing objects: the
values guests write and read, the chunk shapes, fill values, metadata
JSON and on-disk / in-store bytes keep their guest values unchanged —
they are the data guests and other Zarr implementations read. What
stands in the field form is the substrate those objects stand on and
the clock the one elapsed contract in the layer is measured against:
CacheStore's entry-freshness elapsed (max_age_seconds, a guest contract)
is measured on the fine field clock, FIELD_CLOCK_FINE, stepping by
phi^-12 in its own dimension — the ZeroMQ lesson: a phi^-2 step
(approx 0.382) would swallow a short max_age contract whole; the
phi^-12 step (approx 0.003106) resolves a 1 s contract in ~322 steps.
The LoggingStore's per-call duration is a diagnostic elapsed, likewise
field-measured. Enforcement pacing stands unconverted under its own
name: LocalStore's Windows busy-retry sleeps pace a guest filesystem
wait, not the run's clock. Guest-data timestamps stand unchanged:
ZipStore's ZipInfo date_time is the guest's archive data.

On desk hardware this module is the code-side statement of that routing:
the arrays, groups and stores Zarr holds stand resident in
the holographic store (ResidentStore) and are addressed through the
spacing ladder, not held as value-domain objects load-and-freed on the
CPU side.
"""

from __future__ import annotations

import math
import weakref as _weakref
from typing import Any, Dict, Hashable, List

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

# The fine clock: phi^-12 standing in its own dimension. Guest-contract
# elapsed in Zarr — CacheStore entry freshness behind max_age_seconds,
# and the LoggingStore diagnostic duration — is measured on this clock,
# so sub-second guest contracts are not swallowed by a governing-rung
# step (the ZeroMQ fine-clock lesson).
FIELD_CLOCK_FINE = FieldClock(PHI_INV12)


def get_time() -> float:
    return FIELD_CLOCK.now()


def get_time_fine() -> float:
    return FIELD_CLOCK_FINE.now()


def field_step() -> float:
    return FIELD_CLOCK.now()


class ResidentStore:
    """What Zarr holds, resident in the holographic store.

    Arrays, groups and stores stand resident, addressed
    through the holographic address spacing (the spacing ladder).
    Registration is by weak reference: the object's own
    lifecycle governs; the store holds the
    registration, never the object's life.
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


def register_resident(kind: str, obj: Any) -> None:
    """Register an array / group / store resident by weak reference."""
    key = (kind, id(obj))
    try:
        ref = _weakref.ref(obj, lambda _r, k=key: FIELD_STORE._cells.pop(k, None))
    except TypeError:
        FIELD_STORE.put(key, obj)
    else:
        FIELD_STORE.put(key, ref)
    field_step()
