# REVIEW — SymPy, review pass over the build

Reviewer pass over `converted/` after the build, before judging.
Findings named; each was either fixed in the loop or carried to the
record at full strength.

## Findings

1. **The cache contract is real, not the pattern's no-op.** The
   landed Rich pattern's `resident_cached` carries
   `cache_clear = lambda: None`. SymPy's own surface forbids that
   here: `clear_cache()` walks every registered wrapper's
   `cache_clear`, `print_cache` reads `cache_info`, and guests read
   both. The build therefore carries true semantics in
   `sympy/_field.py` (`ResidentMemoState` / `_resident_memo`):
   CacheInfo(hits, misses, maxsize, currsize), a real clear, typed
   keys, LRU eviction, `maxsize` 0/None standings exact, exceptions
   uncached. The library's own surface rules win over the pattern —
   named in RECORD.md, as PyParsing's cache names were.
2. **Frame shape is guest-visible — found by a failing test, fixed.**
   First converted run of `test_numbers.py`: 2 failed. One was this
   review's staging artifact (finding 3). The other was real:
   `test_Rational_new` failed its deprecation-warning stacklevel
   check — the warning landed on `sympy/core/cache.py` instead of
   the test file, because the first form routed a cache miss through
   one extra Python frame (`cache.py` wrapper → `_field` wrapper →
   function) where upstream's C `lru_cache` adds none. Fix:
   `ResidentMemoState` holds lookup/store primitives, and
   `cache.py`'s wrapper calls the function **directly** on a miss.
   Re-run: `test_numbers` 110 passed, 1 skipped, 1 xfailed —
   identical to upstream.
3. **A suite call path that imported the wrong package — discarded,
   not smoothed.** The first "converted" suite attempt ran the
   upstream test files with the converted tree first on PYTHONPATH;
   a probe test asserting `sympy.__file__` proved pytest's conftest
   insertion made those runs import the **upstream** package. Those
   numbers were discarded entirely. The standing method: the five
   test files (plus `test_relational.py`, imported by
   `test_numbers`) copied into the converted tree, run there, then
   removed before staging verification. `test_numbers`' first
   in-tree failure `test_NumberSymbol_comparison` was exactly the
   missing `test_relational` copy — a staging artifact of the
   review method, fixed by the copy, not a conversion finding.
4. **Battery defects (reviewer's own battery, not the library).**
   Two first-run battery checks failed on the *upstream* build
   identically: `bspline_basis` was called with a list of knots
   (unhashable — upstream `lru_cache` raises the same TypeError;
   the documented form is a tuple), and the capture used a
   non-existent `integral` name (`Integral` is the class). Fixed in
   the battery/capture; re-run: upstream 8 core PASS + field FAIL by
   design, converted 9 PASS / 0 FAIL, capture identical. The
   identical failure on both builds is what showed each was the
   battery, not the conversion. A smoke script likewise tried to
   import `print_cache` from the top-level `sympy` namespace, where
   upstream does not export it either — script defect, not a
   conversion finding.
5. **Zero handling checked at the surfaces where it could bite.**
   The battery asserts the singleton identity `(x - x) is S.Zero`
   (not mere equality), `S.Zero == 0` and hash agreement, and
   `(x*0) is S.Zero`, on both builds; the capture prints `S.Zero`
   and `x - x`; `test_numbers`/`test_arit` exercise zero arithmetic
   throughout and pass identically. The field layer introduces no
   numeric zero of its own (floor/clock/spacing verified in
   `compare.py` output). RECORD.md states the meeting at full
   strength.
6. **Cache-site completeness, grep-verified.** Over the converted
   tree, no `functools.lru_cache` import or call remains standing
   (the one remaining grep hit is a docstring in
   `strategies/core.py` mentioning `lru_cache` as documentation).
   Sites: `cache.py` centre (all 55 `cacheit` files route through
   it), `intfunc.igcd`, `bsplines.bspline_basis`,
   `testing.runtests_pytest.sympy_dir` (found in this review pass —
   the last grep hit — and converted). `evalf`'s per-call `_cache`
   and `cached_property` were examined and classified as guest
   contracts / per-instance values, named unconverted in RECORD.md
   rather than silently claimed.
7. **Ground types and mpmath classified from the source, not
   assumed.** `sympy/external/gmpy.py` read directly: `GROUND_TYPES`
   auto-selects gmpy when installed, else python; flint converters
   wired in `numbers.py` and the polys domains under
   `SYMPY_GROUND_TYPES=flint`. All external/compiled or upstream
   machinery, standing as they stand — the record names them at
   full strength and the grade does not reach them.
8. **Interface intact.** No public name removed or re-signed:
   `cacheit`, `clear_cache`, `print_cache`, `CACHE`,
   `SYMPY_CACHE_SIZE` / `SYMPY_USE_CACHE` standings (incl. debug
   mode, which routes through the same `__cacheit`), `igcd`,
   `bspline_basis` all keep their forms; the five suite files —
   which exercise the centre heavily (every test runs on cached
   core evaluation) — pass identically (350 passed, 1 skipped,
   3 xfailed on both builds).

## What the review did not find

After the fixes: no `lru_cache` left standing in the converted tree
as a call (grep-verified); no host clock introduced or left standing
as a run clock in the core (classified sites are guest diagnostics,
named in RECORD.md); no symbolic result altered anywhere the
batteries reach; no build tree, cache or scratch inside `converted/`
(verified at judging: see JUDGE.md).

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
