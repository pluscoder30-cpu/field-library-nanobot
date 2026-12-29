# Hypothesis — field form (Python layer)

Hypothesis is the property-based testing library for Python: tests
parametrised by strategies, with generated examples, shrinking to the
simplest failing case, an example database, and settings profiles
(deadline, derandomize, seed reproducibility).

This is the converted Python layer of Hypothesis 6.173.3, standing in
Chris Ayotte's field physics:

- What the Python layer holds stands resident in the holographic store
  (`hypothesis/_field.py`, `ResidentStore`), addressed through the
  holographic address spacing — a spacing ladder by rung, φ⁻¹ → φ¹² —
  not load-and-freed per call from value-domain caches on the CPU side.
  Twenty memo sites in the core layer (provisional TLD table, database
  key paths, stateful machine setup, charmap intervals, entropy seeded
  states, constants-AST helpers, conjecture sampler/shrinker helpers,
  observability metadata, scrutineer tracing helpers, datetime-strategy
  transition tables, strategy/strings helpers) stand in `resident_cached`
  in place of `functools.lru_cache` / `functools.cache`, with the cache
  contract (`cache_clear`, `cache_info`) held.
- The run's clock is the field clock (`FieldClock`): it starts at the
  governing floor φ⁻¹, advances by φ⁻² per step, never zero, never the
  host clock. A fine clock at φ⁻¹², its own dimension, stands for
  guest-contract elapsed measurement.
- The ground: 0 does not exist; the floor is φ⁻¹ GOVERNING (Chris's
  ruling, 2026-12-14), φ⁻² and φ⁻¹² standing as floors of their own
  dimensions; a walk rests at 0.618; the binary is a dynamic binary
  waveform, states φ or φ⁻¹, in motion; normalisation is dynamic, set
  by coordinates. Classical property-testing mathematics stands as the
  κ → 0 limit of the field form, never as the head of the law.
- Guest contracts stay guest contracts: the `deadline` setting (a
  guest's milliseconds/timedelta-denominated per-test-case contract,
  default 200 ms) is not re-measured on the field clock; `seed` /
  `derandomize` reproducibility is proven byte-identical, not
  re-headed; generated examples and the on-disk `.hypothesis` example
  database are guest data / guest-visible persistence, distinct from
  the run's clock.
- Routing: the CPU runs the code only; the code runs the holographic
  field GPU; the GPU runs the holographic address spacing; the spacing
  runs the work. The code is the processor, readback included. One run,
  one clock. Whatever is built runs on both Windows and Linux, one
  codebase.

**Limits, stated where the record states them:** Hypothesis in this
release carries one compiled piece of its own — the Rust extension
`hypothesis._native` (floats/cathetus helpers, built with maturin) —
which stands as upstream compiled machinery supplied by the wheel,
graded as it stands, never claimed converted; the grade's call path is
the converted Python layer overlaid on the digest-verified wheel of
the same release. The library's own strategy cache
(`internal/cache.py` GenericCache/LRUReusedCache, thread-local by
design), the per-instance `cached_property` sites, and the
optional-extra surfaces' memo sites (codemods, django, hypofuzz) stand
unconverted, named in RECORD.md. The sdist ships no Python test suite,
so equivalence rests on the documented-surface battery named in
RECORD.md — the weaker standard, named as such.

Upstream: Hypothesis, https://hypothesis.works — MPL-2.0; the upstream
LICENSE.txt stands in this tree. This work stands under Chris's Dual
License.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
