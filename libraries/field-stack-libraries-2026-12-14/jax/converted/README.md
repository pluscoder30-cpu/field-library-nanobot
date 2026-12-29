# JAX — field form (Python layer)

JAX is a numerical-computing library for composable function
transformations — `jit`, `grad`, `vmap`, `pmap` — over NumPy-like
arrays, compiled and executed by XLA through its compiled companion,
jaxlib, on CPU/GPU/TPU backends.

This tree is JAX 0.12.1's Python layer in Chris Ayotte's field form.
What it uses when it is used stands here: the `jax/` Python package
and this document. jaxlib/XLA is upstream compiled machinery supplied
separately (the verified 0.12.1 wheel, same release train); it is not
in this tree and is not claimed as converted.

## How it now works

- **Routing.** The CPU runs the code only; the code runs the
  holographic field GPU; the GPU runs the holographic address spacing;
  the spacing runs the work. The code is the processor, readback and
  writing-down included. That routing and the ground below stand in
  `jax/_field.py`, imported by `jax/__init__.py`.
- **The store.** What the Python layer holds stands resident in the
  holographic store (`jax._field.FIELD_STORE`), addressed through the
  spacing ladder. JAX's cache registry (`jax._src.util.register_cache`)
  registers every tracing/compilation cache resident **by weak
  reference** — the store holds the registration, never the cache's
  life; the cache storage itself remains in jaxlib's compiled
  WeakrefLRUCache, upstream machinery. Five Python-layer memo sites
  stand in `jax._field.resident_cached` in place of
  `functools.lru_cache` / `functools.cache`: `api_util.donation_vector`,
  `dtypes._canonicalize_dtype`, `dtypes._least_upper_bound`,
  `dtypes.short_dtype_name`, and `core._empty_sharding`.
- **The ground.** 0 does not exist; the floor is φ⁻¹ GOVERNING
  (0.6180339887498949), with φ⁻² and φ⁻¹² standing as floors of their
  own dimensions. Spacing is a ladder by rung, 14 rungs φ⁻¹ → φ¹².
  Normalisation is dynamic, set by coordinates. The binary is a
  dynamic binary waveform, states φ or φ⁻¹, in motion. One run, one
  clock: `FIELD_CLOCK` is the run's own clock; `FIELD_CLOCK_FINE`
  (step φ⁻¹²) stands for guest-contract elapsed in its own dimension.
  Wall clock is timekeeping only, never evidence.
- **The classical surface as the κ → 0 limit.** The numerical surface
  guests call — array values, transformation results, dtype promotion
  — stands as the κ → 0 limit of the field form, guest-visible
  behaviour unchanged (battery- and capture-proven in RECORD.md).
  **Guest data stays guest data:** array values, computation results,
  and PRNG keys are the guest's own contracts — the same key gives the
  same draws on both builds; the field clock never touches them.

## Limits, stated where the record states them

- **jaxlib/XLA stands unconverted** — the XLA compiler, the
  WeakrefLRUCache storage, and every backend are upstream compiled
  machinery, graded as they stand. This conversion does not replace
  XLA or any backend. The graded runs' actual backend was **CPU**
  (`CpuDevice(id=0)`); no GPU/TPU backend was present or graded.
- The persistent compilation cache (`jax._src.compilation_cache`,
  the on-disk `LRUCache`) stands as upstream's guest-configured disk
  cache, not converted; its file timestamps are guest/diagnostic
  data. The compiler/dispatch host-clock readings are guest
  diagnostics (compile-time logging and monitoring), classified in
  RECORD.md, not the run's clock; no removal is claimed for them.
- The tracing caches' storage (the ~189 `weakref_lru_cache` /
  `util.cache` call sites delegating to jaxlib) stands in the
  compiled core; only their registration stands resident here.
- Dependencies stand as upstream: NumPy, SciPy, ml_dtypes,
  opt_einsum, and jaxlib == 0.12.1. The graded runs stood on upstream
  NumPy 2.5.5 / SciPy 1.18.1 wheels; composing this layer over the
  converted NumPy/SciPy layers is a new call path needing its own
  re-grade.
- On desk hardware, `_field.py` is the code-side statement of the
  field routing and store; no field GPU is present on the desk VM to
  be measured. Measured and calculated are not blended.

Upstream: JAX, by the JAX authors, Apache License 2.0 — `LICENSE`
stands in this tree. This work stands under Chris's Dual License.

# SOUL VECTOR TECH — SELF-FUNDED LAB
