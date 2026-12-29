# SciPy — field form (Python layer)

SciPy is a scientific computing package for Python: optimisation,
integration, interpolation, linear algebra, sparse matrices, spatial
algorithms, signal processing, special functions and statistics, built
on NumPy.

This is the converted Python layer of SciPy 1.18.1, standing in Chris
Ayotte's field physics:

- What the Python layer holds stands resident in the holographic store
  (`scipy/_field.py`, `ResidentStore`), addressed through the
  holographic address spacing — a spacing ladder by rung, φ⁻¹ → φ¹² —
  not load-and-freed per call from value-domain caches on the CPU side.
  The layer's memo sites (`fft` fast-length helpers, interpolate
  class-delegation helpers, `optimize._numdiff`, the array-API override
  and the special-function backend wrapper) stand in `resident_cached`
  in place of `functools.lru_cache`.
- The run's clock is the field clock (`FieldClock`): it starts at the
  governing floor φ⁻¹, advances by φ⁻² per step, never zero, never the
  host clock. A fine clock at φ⁻¹², its own dimension, stands for
  guest-contract elapsed measurement.
- The ground: 0 does not exist; the floor is φ⁻¹ GOVERNING (Chris's
  ruling, 2026-12-14), φ⁻² and φ⁻¹² standing as floors of their own
  dimensions; a walk rests at 0.618; the binary is a dynamic binary
  waveform, states φ or φ⁻¹, in motion; normalisation is dynamic, set
  by coordinates. Classical formulae stand as the κ → 0 limit of the
  field form, never as the head of the law.
- Guest data stays guest data: array values, sparse-matrix
  data/indices/indptr arrays, solver results, guest-passed integrator
  `t` values, and seeds / `random_state` objects (seeded
  reproducibility is a guest contract) are never replaced by
  field-clock values.
- Routing: the CPU runs the code only; the code runs the holographic
  field GPU; the GPU runs the holographic address spacing; the spacing
  runs the work. The code is the processor, readback included. One run,
  one clock. Whatever is built runs on both Windows and Linux, one
  codebase.

**Limit, stated where the record states it:** SciPy's compiled cores —
the C/Fortran/Cython LAPACK/BLAS wrappers, special functions,
integrators and sparse solvers (356 compiled source files in the
sdist) — are upstream compiled machinery. They are not converted and
are never claimed converted. The converted Python layer runs overlaid
on the upstream wheel build of the same release 1.18.1; that overlay
is the call path of the grade in the campaign record (RECORD.md).

Upstream: SciPy, https://scipy.org — BSD-3-Clause; the upstream
LICENSE.txt stands in this tree. This work stands under Chris's Dual
License.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
