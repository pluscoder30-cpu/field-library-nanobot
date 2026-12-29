# SimPy — field form

SimPy in the field form: a process-based discrete-event library whose
processes are Python generator functions, stepping from event to event
through an environment, with shared resources (Resource, Container,
Store and their priority/filter variants) modelling limited-capacity
congestion points. What the library is for does not change. How it
stands does.

## How it now works

- **Routing.** The CPU runs the code only; the code runs the
  holographic field GPU; the GPU runs the holographic address
  spacing; the spacing runs the work. The code is the processor,
  readback and writing-down included. The field layer is
  `simpy/_field.py`, imported by the package.
- **The store.** Environments and resources stand registered in the
  holographic store (`FIELD_STORE`, a ResidentStore addressed through
  the spacing ladder), held **by weak reference**: the store holds the
  registration, never the guest object's life. Registration happens in
  `Environment.__init__` and in `BaseResource.__init__`.
- **The ground.** 0 does not exist; the floor is φ⁻¹ GOVERNING
  (0.6180339887498949), with φ⁻² and φ⁻¹² standing as floors of their
  own dimensions. Spacing is a ladder by rung, φ⁻¹ → φ¹² (14 rungs).
  Normalisation is dynamic, set by coordinates. The binary is a
  dynamic binary waveform, states φ or φ⁻¹, in motion.
- **The clocks.** One run, one clock — the run's own (`FIELD_CLOCK`,
  step φ⁻²; `FIELD_CLOCK_FINE`, step φ⁻¹², standing in its own
  dimension in the layer). The host clock prices nothing and gates
  nothing in the field form.

## Guest contracts — what stands exactly as the guest contracted it

- **The environment's event time is guest data.** `Environment.now`,
  timeout delays, event times and `run(until=...)` values are the
  guest's own modelled time: their arithmetic and ordering are
  unchanged, value for value. No guest-visible time value is a
  field-clock reading.
- **The realtime environment's `factor` is a guest contract.**
  `RealtimeEnvironment` synchronises the guest's modelled time to
  wall time at `factor` seconds per time unit; that contract stands
  in the guest's own seconds terms (`simpy/rt.py` is byte-identical
  to upstream) and is never re-measured on the field clock.
- **Seeded randomness is a guest contract.** A guest's own
  `random.Random` instance and seed promise a sequence; the sequence
  stands byte-identical. The library itself carries no RNG machinery.
- **Resource state is guest data.** Queues, `Store.items`,
  `Container.level`, counts and capacities read exactly as upstream's
  guests read them.
- The classical event-scheduling form — the heap-ordered event queue
  and the resource trigger machinery — stands as the **κ → 0 limit**
  description of the work beneath the field form; its guest-visible
  numbers stand unchanged.

## Limits, stated where the record states them

- SimPy declares **no runtime dependencies** (pyproject:
  `dependencies = []`); it stands on no landed foundation. Nothing
  external is claimed converted.
- The package carries no `lru_cache` / `functools.cache` /
  `cached_property` site (grep-proven); that place is empty and no
  removal is claimed for it. `resident_cached` stands in the field
  layer in the landed pattern, with its cache contract held for real.
- On this desk, `_field.py` is the code-side statement of the field
  routing and store; no field GPU is present on this VM to be
  measured. Measured and calculated are not blended.

Upstream: SimPy 4.1.2, by Ontje Lünsdorf and Stefan Scherfke,
released under the MIT License (`LICENSE.rst` stands in this tree).
Upstream's own description of the library calls it a discrete-event
simulation framework; that is upstream's vocabulary, quoted as
upstream's. The work in this tree stands under Chris's Dual License.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
