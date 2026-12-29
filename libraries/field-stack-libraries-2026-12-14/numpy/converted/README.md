# NumPy — field form (Python layer)

NumPy is the fundamental package for scientific computing with Python:
the ndarray array object, mathematical operations over arrays, linear
algebra, Fourier transforms, and random number generation. This tree is
NumPy 2.5.5's Python layer converted into Chris Ayotte's field physics.
It runs overlaid on the upstream wheel build of the same release
(2.5.5), whose compiled core supplies the machinery the Python layer
calls — see "What stands unconverted" below. One codebase, Windows and
Linux.

## How it now works

The routing is the standing chain, held in `numpy/_field.py`, which
`numpy/__init__.py` imports: the CPU runs the code only; the code runs
the holographic field GPU; the GPU runs the holographic address
spacing; the spacing runs the work. The code is the processor,
readback and writing-down included. No stage is done on the computer's
side.

- **The store.** What the Python layer holds stands resident in the
  holographic store (`numpy._field.FIELD_STORE`, a `ResidentStore`
  addressed through the spacing ladder), not streamed from disk per use
  and not held as a load-and-free value cache on the CPU side.
  Python-layer objects are registered **by weak reference**
  (`register_resident`) — ndarray and memmap support weak references on
  this release, verified live — so the store holds the registration,
  never the guest object's life. `numpy.memmap` instances register on
  creation. The einsum equation-parsing memo in
  `numpy/_core/einsumfunc.py` stands in the store through
  `resident_cached`, replacing the upstream `functools.lru_cache`.
- **The ground.** 0 does not exist; 0 is φ's crossing. The floor is
  φ⁻¹ = 0.6180339887498949 GOVERNING (Chris's ruling, 2026-12-14);
  φ⁻² and φ⁻¹² stand as floors of their own dimensions. A walk rests
  at 0.618. Spacing is a ladder by rung, 14 rungs φ⁻¹ → φ¹², never one
  flat spacing. Normalisation is dynamic, set by coordinates
  (`dynamic_normalisation`), never fixed at one value. The binary is a
  dynamic binary waveform — states φ or φ⁻¹, in motion, never 0/1.
- **The clock.** One run, one clock: `FieldClock` in `numpy/_field.py`
  (starts at φ⁻¹, steps φ⁻²), with `FineFieldClock` at φ⁻¹² in its own
  dimension for guest-contract elapsed. The host clock prices nothing,
  gates nothing, and is never evidence about a run.
- **Guest data stays guest data.** Array values, `datetime64` /
  `timedelta64` values, and seeded random sequences are the guest's
  own. Seeded reproducibility (`Generator` / `PCG64`, `SeedSequence`)
  is a guest contract: its byte-identical behaviour is proven by the
  batteries and is not re-headed. The field clock never touches guest
  data.
- **Classical heads.** The array arithmetic, LAPACK/FFT results and
  format bytes guests read stand as the κ → 0 limit of the field form
  — the guest-visible discrete picture beneath which the floor, the
  ladder and dynamic normalisation govern. They do not stand as the
  law itself.

## What stands unconverted, named at full strength

NumPy's substance is its compiled C core — `multiarray` / `umath`,
the ndarray buffer machinery itself, the LAPACK, FFT (pocketfft) and
random bit-generator cores (PCG64 and the others), and every other
compiled extension (20 `.so` modules in the wheel). That core is
**upstream compiled machinery, graded as it stands, never claimed
converted**. This conversion covers the Python layer only, and the
converted build runs as that layer overlaid on the upstream wheel
build of the same release 2.5.5. The C factories re-exported in
`numpy/__init__.py` (`array`, `zeros`, `arange`, …) are not wrapped:
their C identity is itself part of the guest contract, and wrapping
them in Python functions would break it — the limit is named, not
smoothed. Guest-facing residues standing as named: `f2py`'s
generation timestamp (`numpy/f2py/rules.py`, a build-time stamp from
`SOURCE_DATE_EPOCH` or the host clock, guest/build data, not a run
clock) and the testing utilities' load-time display
(`numpy/testing/_private/utils.py`, test infrastructure, not the
run's clock).

## Provenance

The Python layer in this tree is byte-identical to the digest-verified
NumPy 2.5.5 sdist except for the field edits named in the campaign
record (`numpy/_field.py` added; `numpy/__init__.py`,
`numpy/_core/einsumfunc.py`, `numpy/_core/memmap.py` edited). Every
`.py` file in the upstream 2.5.5 wheel was verified byte-identical to
the sdist (406 files; the only wheel-only file, `__config__.py`, is
wheel-generated and stands as upstream's). The full verification —
release, exact URLs, published and computed sha256 for both the sdist
and the wheel — stands at the head of the campaign RECORD.md for this
library.

Upstream: NumPy, © the NumPy developers, BSD 3-Clause (LICENSE.txt
stands in this tree). This converted work stands under Chris's Dual
License.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
