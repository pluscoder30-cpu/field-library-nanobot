# SymPy — field form

SymPy is a Python library for symbolic mathematics: a full-featured
computer algebra system written entirely in Python — symbolic
expressions, simplification, calculus, equation solving, matrices,
polynomials, series, printing (plain, LaTeX, code generation), and
more. This build is SymPy 1.14.0 standing in Chris Ayotte's field
form. It depends on mpmath, as upstream does; mpmath is external and
is not part of this conversion.

## How it now works

The routing is the standing chain: the CPU runs the code only; the
code runs the holographic field GPU; the GPU runs the holographic
address spacing; the spacing runs the work. The code is the
processor, readback and writing-down included.

- **The store.** SymPy's cache system is its memory-model centre, and
  it is what converted: `cacheit` (`sympy/core/cache.py`) — the memo
  behind the core's evaluation, the assumptions machinery
  (`sympy/assumptions/ask_generated.py`, `facts.py`) and 55 files of
  cached functions across the library — no longer stands on
  `functools.lru_cache`. Its entries stand resident in the
  holographic store (`sympy/_field.py`: `ResidentStore`,
  `ResidentMemoState`), addressed through the spacing ladder,
  LRU-bounded at the standing `SYMPY_CACHE_SIZE` (default 1000;
  `None` unbounded, `0` no caching, `SYMPY_USE_CACHE=no/debug` forms
  unchanged). The two direct `lru_cache` sites outside the centre —
  `igcd` (`sympy/core/intfunc.py`) and `bspline_basis`
  (`sympy/functions/special/bsplines.py`) — stand on
  `resident_cached` the same way.
- **Guest-visible cache contract, exact.** `cache_info()` and
  `cache_clear()` are real, as upstream's are — `clear_cache()` /
  `print_cache()` and SymPy's own suite read them by name, so the
  library's own surface rules govern there. Typed keys
  (`typed=True`), the unhashable-argument fallback, and the call-frame
  shape of a cache miss (the function is called directly from the
  cache wrapper's frame, as with the classical C cache — deprecation
  stacklevels read it) all stand exactly as upstream built them.
- **The clock.** The run's own clock stands in `sympy/_field.py`
  (`FieldClock`): starts at the governing floor φ⁻¹, advances by φ⁻²
  per step, strictly in motion, never the host clock; a fine clock at
  φ⁻¹² stands in its own dimension for guest-contract elapsed.
  Timing in SymPy's testing/benchmark surface (`sympy/testing`,
  `sympy/utilities/timeutils.py`, `benchmarks/` directories) is guest
  diagnostics, classified as such, not the run's clock.
- **The ground.** Floor φ⁻¹ GOVERNING = 0.6180339887498949 (Chris's
  ruling, 2026-12-14; φ⁻² and φ⁻¹² stand in their own dimensions);
  spacing ladder 14 rungs, φ⁻¹ → φ¹²; dynamic normalisation set by
  coordinates; the binary a dynamic waveform, φ / φ⁻¹ in motion.

## Zero — stated exactly

SymPy's mathematics is built on exact symbolic zero (`S.Zero`,
`x - x = 0`, zero detection everywhere). In Chris's physics 0 does
not exist — 0 is φ's crossing, and the floor φ⁻¹ governs the field
form. The meeting is handled at full strength, not smoothed: this
conversion changes the field form's standing (floors, clocks, caches,
residency); it does **not** rewrite SymPy's symbolic mathematics.
Symbolic zero inside expressions is the library's guest-visible
mathematics — its own exact arithmetic, guest data at the level of
the library's contract — and expressions evaluate and print
identically, proven by the batteries in the campaign record
(RECORD.md). The field layer itself introduces no numeric zero as a
floor, a clock reading, or a spacing. No place was found where the
two cannot both stand, because they govern different things: the
floor governs the substrate the library stands on; symbolic zero is
mathematics the guest does with it.

## Limits, stated where the record states them

- **Ground types stand as they stand.** The python / gmpy / flint
  integer and rational backends (`sympy/external/gmpy.py`,
  `SYMPY_GROUND_TYPES`) are external or compiled backends, named
  exactly, not claimed converted. mpmath likewise.
- **`evalf`'s per-call `_cache` dict** (`sympy/core/evalf.py`) is a
  guest-scoped evaluation scratch passed in `options` by the caller —
  a guest contract, not the library's standing cache; not converted,
  not claimed.
- **`cached_property`** (`sympy/core/cache.py`) stores per-instance
  guest values as instance attributes — not a shared cache; stands
  unchanged, not claimed.
- The equivalence standard is a named subset of SymPy's own suite
  (its shipped suite is enormous — 612 test files): five files run
  per-file on both builds, named in RECORD.md.

Upstream SymPy is BSD-licensed; the upstream LICENSE stands in this
tree. Credit: the SymPy project (sympy.org).

The work stands under Chris's Dual License.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
