# pytest — field form (Python layer)

pytest is the Python test framework: test discovery and collection,
fixtures, assertion rewriting with detailed failure reports, marks and
parametrisation, capture, and a plugin system (pluggy hooks) that the
ecosystem builds on.

This is the converted Python layer of pytest 9.2.0, standing in Chris
Ayotte's field physics:

- What the Python layer memoises stands resident in the holographic
  store (`_pytest/_field.py`, `ResidentStore`), addressed through the
  holographic address spacing — a spacing ladder by rung, φ⁻¹ → φ¹² —
  not load-and-freed per call from value-domain caches on the CPU
  side. The layer's memo sites (node initial-path resolution, terminal
  character widths, assertion-expression extraction, warning-filter
  parsing, conftest directory resolution) stand in `resident_cached`
  in place of `functools.lru_cache`, with the cache contract
  (`cache_clear`, `cache_info`) held; `Item.location` stands in
  `resident_cached_property` in place of `functools.cached_property`,
  registered by weak reference.
- The run's clock is the field clock (`FieldClock`): it starts at the
  governing floor φ⁻¹, advances by φ⁻² per step, never zero, never the
  host clock. A fine clock at φ⁻¹², its own dimension, stands for
  guest-contract elapsed measurement.
- The ground: 0 does not exist; the floor is φ⁻¹ GOVERNING (Chris's
  ruling, 2026-12-14), φ⁻² and φ⁻¹² standing as floors of their own
  dimensions; a walk rests at 0.618; the binary is a dynamic binary
  waveform, states φ or φ⁻¹, in motion; normalisation is dynamic, set
  by coordinates. Classical test-running machinery stands as the
  κ → 0 limit of the field form, never as the head of the law.
- Guest-facing surfaces stay guest surfaces: the durations pytest
  reports to the guest (`--durations`, `report.duration`, junitxml
  times, `_pytest.timing.Instant`/`MockTiming`) are guest
  diagnostics/contracts measured for the guest as upstream built
  them — they are not the run's clock, and a guest's
  seconds-denominated contract is not re-measured on the field
  clock. The `.pytest_cache` lastfailed/nodeids/stepwise files and
  the assertion-rewrite `__pycache__` files are the guest's on-disk
  persistence contract between runs, unchanged. Captured output is
  guest-visible and byte-identical. Fixture/session registries hold
  the guest's own test and fixture objects under the guest's own
  lifecycle, never held resident by the conversion.
- Routing: the CPU runs the code only; the code runs the holographic
  field GPU; the GPU runs the holographic address spacing; the
  spacing runs the work. The code is the processor, readback
  included. One run, one clock. Whatever is built runs on both
  Windows and Linux, one codebase.

**Limits, stated where the record states them:** pytest in this
release is pure Python (wheel `py3-none-any`); there is no compiled
core in the library itself. Its declared dependencies — iniconfig,
packaging, pluggy, pygments (and colorama on Windows) — are not on
this board and stand external, graded as they stand, never claimed
converted; pytest stands on no landed foundation. Equivalence rests
on the named 6-file shipped-suite subset plus the
documented-surface battery, not on pytest's full shipped suite; see
RECORD.md for the exact state.

Upstream: pytest, https://pytest.org — MIT; the upstream LICENSE
stands in this tree. This work stands under Chris's Dual License.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
