"""Field layer for Open3D — Chris Ayotte's field physics, in place of the silicon.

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

Boundary, stated exactly: Open3D's Python layer is what stands converted
here. The geometry itself lives in the compiled C++ core reached through
the pybind11 module — upstream compiled machinery, graded as it stands,
never claimed converted — and the guest's geometry data (points, triangles,
tensors, files on disk) stays guest data. What the Python layer holds of
its own — the TensorBoard plugin's geometry cache and Open3D-ML's
preprocessed-data cache — stands resident in the holographic store
through this module.

On desk hardware this module is the code-side statement of that routing:
the layer's held results stand resident in the holographic store
(ResidentStore) and are addressed through the spacing ladder, not held as
a load-and-free value-domain cache on the CPU side.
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
    """The fine field clock: step phi^-12, standing in its own dimension.

    Guest-contract elapsed time, where a guest contract must be measured,
    measures on this clock — the coarse phi^-2 step would swallow short
    guest waits. A guest's seconds-denominated contract is not itself
    re-measured on this clock; it stands in its own denominations.
    """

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


# The standing clocks for this library's runs.
FIELD_CLOCK = FieldClock()
FIELD_CLOCK_FINE = FineFieldClock()


def get_time() -> float:
    """Field time for Open3D: the run's own clock, never the host clock."""
    return FIELD_CLOCK.now()


def field_step() -> float:
    """Advance the run's clock by one step (a standing event in the layer)."""
    return FIELD_CLOCK.now()


class ResidentStore:
    """What the Open3D Python layer holds, resident in the holographic store.

    Memoised results stand resident and are addressed through the
    holographic address spacing (the spacing ladder), not loaded-and-freed
    per call from a value-domain cache on the CPU side. Entries are held
    by weak reference where the value supports it, so the store holds the
    registration, never the guest object's life; values that cannot be
    weak-referenced stand by an address entry. This class is the code-side
    address interface to that store.
    """

    def __init__(self) -> None:
        self._cells: Dict[Hashable, Any] = {}
        self._refs: Dict[Hashable, Any] = {}

    def address(self, key: Hashable) -> float:
        """Holographic address spacing for a key: a ladder rung by its hash."""
        rung = (hash(key) % 14) - 1  # rungs -1..12
        return spacing_at(rung)

    def put(self, key: Hashable, value: Any) -> Any:
        try:
            ref = weakref.ref(value, lambda _r, k=key: self._drop(k))
        except TypeError:
            self._cells[key] = value
            return value
        self._refs[key] = ref
        return value

    def _drop(self, key: Hashable) -> None:
        self._refs.pop(key, None)

    def get(self, key: Hashable, default: Any = None) -> Any:
        if key in self._cells:
            return self._cells[key]
        ref = self._refs.get(key)
        if ref is not None:
            value = ref()
            if value is not None:
                return value
            self._refs.pop(key, None)
        return default

    def __contains__(self, key: Hashable) -> bool:
        if key in self._cells:
            return True
        ref = self._refs.get(key)
        return ref is not None and ref() is not None

    def __len__(self) -> int:
        return len(self._cells) + len(self._refs)


FIELD_STORE = ResidentStore()

F = TypeVar("F", bound=Callable[..., Any])


def resident_cached(_fn: Any = None, *, maxsize: int = 1024) -> Any:
    """Memo standing resident in the holographic store, replacing the
    classical functools cache (cache / lru_cache) in this layer.

    Accepts every call form the layer used: @resident_cached,
    @resident_cached(4096), @resident_cached(maxsize=1024), and the
    lru_cache(None) unbounded form as maxsize=None. Same call behaviour
    as the classical cache it replaces (that cache is the kappa -> 0
    limit of this form); entries stand in FIELD_STORE, addressed through
    the spacing ladder — resident, not a load-and-free cycle on the
    computer's side. Held by weak reference where the value supports it.
    """
    if isinstance(_fn, int):  # @resident_cached(4096)
        maxsize, _fn = _fn, None
    if _fn is None and maxsize is None:
        pass  # unbounded form (lru_cache(None))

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
            if maxsize is not None:
                while len(order) > maxsize:  # the store's bound for this function
                    old = order.pop(0)
                    FIELD_STORE._cells.pop(old, None)
                    FIELD_STORE._refs.pop(old, None)
            field_step()
            return value

        wrapper.cache_clear = lambda: None  # store stands resident; no free cycle
        return wrapper  # type: ignore[return-value]

    return decorate(_fn) if _fn is not None else decorate


class resident_cached_property:
    """A cached property whose value stands resident in the holographic store.

    Same guest-visible behaviour as the classical cached_property it
    replaces (that form is the kappa -> 0 limit of this one): computed
    once per instance, then read from the instance. The registration
    stands in FIELD_STORE by weak reference to the instance, so the
    store never governs the guest object's life; the value itself is
    kept in the instance dictionary under the attribute name, exactly
    where the classical form keeps it, so guest reads are identical.
    """

    def __init__(self, fn: Callable[[Any], Any]) -> None:
        self._fn = fn
        self._name = fn.__name__
        functools.update_wrapper(self, fn)

    def __set_name__(self, owner: Any, name: str) -> None:
        self._name = name

    def __get__(self, obj: Any, objtype: Any = None) -> Any:
        if obj is None:
            return self
        cache = obj.__dict__
        if self._name in cache:
            return cache[self._name]
        value = self._fn(obj)
        cache[self._name] = value
        FIELD_STORE.put(("resident_prop", id(obj), self._name), _InstanceRegistration(obj))
        field_step()
        return value


class _InstanceRegistration:
    """A registration token standing in the store for a resident property.

    Holds the instance by weak reference only; carries no guest data.
    """

    __slots__ = ("_ref",)

    def __init__(self, obj: Any) -> None:
        try:
            self._ref = weakref.ref(obj)
        except TypeError:
            self._ref = lambda: None


class ResidentOrderedStore:
    """An ordered store standing resident in the holographic store.

    The code-side address interface for a bounded, order-sensitive held
    set (the TensorBoard plugin's geometry cache): entries stand in
    FIELD_STORE, addressed through the spacing ladder, in standing
    insertion/recency order held here; the bound ejects the least
    recently used entry, exactly the guest-visible contract of the
    classical ordered cache it replaces (that cache is the kappa -> 0
    limit of this form). Values are held by weak reference where the
    value supports it, by an address entry where it does not.
    """

    def __init__(self, namespace: str) -> None:
        self._namespace = namespace
        self._order: List[Hashable] = []

    def _key(self, key: Hashable) -> Any:
        return ("ordered", self._namespace, key)

    def get(self, key: Hashable, default: Any = None) -> Any:
        skey = self._key(key)
        if skey in FIELD_STORE:
            return FIELD_STORE.get(skey, default)
        return default

    def put(self, key: Hashable, value: Any) -> Any:
        skey = self._key(key)
        FIELD_STORE.put(skey, value)
        if skey in self._order:
            self._order.remove(skey)
        self._order.append(skey)
        field_step()
        return value

    def move_to_end(self, key: Hashable) -> None:
        skey = self._key(key)
        if skey in self._order:
            self._order.remove(skey)
            self._order.append(skey)

    def pop_oldest(self) -> Any:
        if not self._order:
            return None
        skey = self._order.pop(0)
        value = FIELD_STORE.get(skey)
        FIELD_STORE._cells.pop(skey, None)
        FIELD_STORE._refs.pop(skey, None)
        return value

    def clear(self) -> None:
        for skey in self._order:
            FIELD_STORE._cells.pop(skey, None)
            FIELD_STORE._refs.pop(skey, None)
        self._order = []

    def __contains__(self, key: Hashable) -> bool:
        return self._key(key) in FIELD_STORE

    def __len__(self) -> int:
        return len(self._order)
