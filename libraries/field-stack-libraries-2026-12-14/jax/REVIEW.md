# REVIEW — JAX (jax) (foundation slot F13), review pass over the build

Reviewer pass over `converted/` after the build, before judging.
Findings named; each was either fixed in the loop or carried to the
record at full strength.

## Findings

1. **Battery assertion defect (reviewer's own battery, caught by the
   upstream standard run).** The first upstream battery run failed
   `dtype_promotion_memo_paths`: the battery asserted
   `promote_types(float32, int64) == float64` and a float64
   `result_type`, but on the desk's default (x64 disabled) upstream
   JAX promotes both to float32 — the library was right, the battery
   was wrong. Fixed in the battery (int32/float32 promotion, verified
   against upstream interactively first), upstream standard re-run
   clean (10 core PASS) before any converted run was graded. No
   number was taken from the failed run. The same class of defect
   recurred in the supplementary smoke (`jax.scipy.linalg.norm` does
   not exist; `jnp.linalg.norm` does) — fixed in the smoke, re-run
   identical on both builds: softmax
   `[0.090031, 0.244728, 0.665241]`, norm `5.0`, seeded uniform
   `[0.9476670026779175, 0.9785798788070679]`, backend `cpu`.
2. **No shipped test suite in the sdist.** The sdist carries no
   `tests/` directory; the equivalence standard is the
   documented-surface battery (10 core checks), a weaker standard
   than a shipped suite. Recorded as such in RECORD.md's diagnosis
   and in the grade's named limits — not smoothed. Tests needing
   GPU/TPU or multi-device backends stand outside any subset this
   desk could carry, named in the record.
3. **Conversion scope held to the Python layer's own sites.** The
   diff of the converted tree against the digest-verified sdist is
   exactly five edited files plus the new `_field.py`:
   `jax/__init__.py`, `jax/_src/util.py`, `jax/_src/api_util.py`,
   `jax/_src/dtypes.py`, `jax/_src/core.py` (`diff -rq`, read back).
   No other file was touched; in particular the tracing caches'
   storage delegation to jaxlib's compiled `WeakrefLRUCache` was not
   rewritten, and no XLA/backend code was touched — the boundary is
   named in the record, not blurred.
4. **Resident registration is live, measured.** After
   `import jax` on the converted build, `FIELD_STORE` held 108
   registrations; after a first `jnp` computation, 113. The
   `register_cache` hook registers by weak reference inside a
   try/except so a registration failure can never break the library's
   own cache management — the battery's
   `config_enable_x64_clear_caches` check exercises
   `jax.clear_caches()` and re-computation after it, passing.
5. **`resident_cached` call forms checked at the converted sites.**
   The five sites used three upstream forms — bare
   `@functools.cache` (×3), `@functools.lru_cache(512)` (×1),
   `@lru_cache(maxsize=4096)` (×1) — and `resident_cached` accepts
   all three (the Rich pattern). A grep confirmed none of the five
   functions has a `.cache_clear` / `.cache_info` caller in the
   layer whose behaviour the conversion would change
   (`cache_clear` on the wrapper is the standing no-op form; the
   registry-level `clear_all_caches` path is untouched and
   battery-proven).
6. **Circular-import check.** `_field.py` imports only `functools`,
   `math`, `weakref`, `typing`. The converted modules import it as
   `jax._field` (top-level in `__init__.py`, `api_util.py`,
   `dtypes.py`, `core.py`; lazy inside `util.register_cache`, the
   earliest-loaded of the five). Full battery import order exercised
   (import jax, jax.numpy, jax.scipy via the smoke, jax.nn) without
   import errors on the converted build.
7. **Host-clock residue, honestly scoped.** Grep over the converted
   tree confirms the diagnostic sites stand exactly as classified in
   RECORD.md hiding place 3 — `compiler.py` and `dispatch.py`
   monotonic/time readings (guest diagnostics), `lru_cache.py`
   `time_ns` file stamps (guest/diagnostic data), the cluster
   timeout budget (guest contract). No removal is claimed for any of
   them; the record classifies, it does not claim.
8. **Interface intact.** No public name removed or re-signed:
   `donation_vector`, the dtype functions, and `_empty_sharding`
   keep their signatures and call behaviour through
   `resident_cached`; `register_cache` keeps its signature and its
   registry effect. Capture byte-identical to upstream, including
   the PRNG draws and the `make_jaxpr` text.

## What the review did not find

No `__pycache__` / `.pyc` in the staged tree (verified: 648 files,
0 caches — all runs used `python -B` /
`PYTHONDONTWRITEBYTECODE=1`); no build tree or scratch inside
`converted/`; no claim in the rewritten README beyond the record's
reach (jaxlib/XLA unconverted, CPU backend named, disk compilation
cache and config store named as standing); no blended
measured/calculated numbers — every number in RECORD.md is from this
session's runs, read back.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
